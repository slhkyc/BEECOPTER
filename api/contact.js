import nodemailer from 'nodemailer';

export default async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ message: 'Method Not Allowed' });
  }

  const { name, phone, email, service, message, kvkk_onay } = req.body;

  if (!name || !email || !message) {
    return res.status(400).json({ message: 'Lütfen zorunlu alanları doldurun.' });
  }

  // Create transporter using environment variables
  const transporter = nodemailer.createTransport({
    host: process.env.SMTP_HOST || 'mx-out04.natrohost.com', // or mail.beecopter.com.tr
    port: process.env.SMTP_PORT || 465,
    secure: true, // true for 465, false for other ports
    auth: {
      user: process.env.SMTP_USER,
      pass: process.env.SMTP_PASS,
    },
  });

  try {
    // Send email
    await transporter.sendMail({
      from: `"BeeCopter Web Formu" <${process.env.SMTP_USER}>`, 
      to: process.env.CONTACT_EMAIL || 'bilgi@beecopter.com.tr', 
      replyTo: email,
      subject: `Yeni İletişim Mesajı: ${service || 'Genel'}`,
      text: `
İsim: ${name}
Telefon: ${phone || 'Belirtilmedi'}
E-posta: ${email}
Hizmet Türü: ${service || 'Belirtilmedi'}
KVKK Onayı: ${kvkk_onay === 'evet' ? 'Evet' : 'Hayır'}

Mesaj:
${message}
      `,
      html: `
        <h3>Yeni İletişim Formu Mesajı</h3>
        <p><strong>İsim:</strong> ${name}</p>
        <p><strong>Telefon:</strong> ${phone || 'Belirtilmedi'}</p>
        <p><strong>E-posta:</strong> ${email}</p>
        <p><strong>Hizmet Türü:</strong> ${service || 'Belirtilmedi'}</p>
        <p><strong>KVKK Onayı:</strong> ${kvkk_onay === 'evet' ? 'Evet' : 'Hayır'}</p>
        <hr/>
        <p><strong>Mesaj:</strong></p>
        <p>${message.replace(/\n/g, '<br>')}</p>
      `,
    });

    return res.status(200).json({ message: 'Mesajınız başarıyla gönderildi! En kısa sürede size döneceğiz.' });
  } catch (error) {
    console.error('Email sending error:', error);
    return res.status(500).json({ message: 'Mesaj gönderilirken bir hata oluştu.', error: error.message });
  }
}
