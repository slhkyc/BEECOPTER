#!/bin/bash

# Ensure assets dir exists
mkdir -p assets

echo "Downloading CSS..."
curl -sL "https://beecopter.com.tr/_next/static/chunks/95a972498f5a75ee.css" > style.css

echo "Rewriting HTML..."
# Replace CSS link
perl -pi -e 's|href="/_next/static/chunks/95a972498f5a75ee\.css"|href="style.css"|g' index.html

# Replace Next.js image URLs with direct absolute URLs for simplicity, then download them.
# A Next.js URL is like /_next/image?url=%2Fimages%2Flogo.webp&w=...
# We will just extract all such URLs using grep
grep -o 'url=%2F[^&" ]*' index.html | awk -F'=' '{print $2}' | sort | uniq | while read encoded_url; do
    # Decode %2F to /
    decoded=$(echo "$encoded_url" | sed 's/%2F/\//g' | sed 's/%20/ /g')
    
    # Filename
    filename=$(basename "$decoded")
    # safe filename (replace spaces with underscore)
    safename=$(echo "$filename" | sed 's/ /_/g')
    
    echo "Downloading $decoded to assets/$safename..."
    # Download
    curl -sL "https://beecopter.com.tr$decoded" > "assets/$safename"
    
    # Replace in HTML (we replace the full /_next/image... pattern that contains this URL)
    # Actually, it's easier to just replace the whole encoded string inside the HTML with the local path,
    # but the HTML has srcSet and sizes.
    # Let's just do a global replace of /_next/image?url=ENCODED... with assets/safename
    # To do this safely, we can replace any string starting with /_next/image?url=$encoded_url... up to the next space or quote
    perl -pi -e "s|/_next/image\?url=\Q$encoded_url\E[^&\"' ]*(?:&[^&\"' ]*)*|assets/$safename|g" index.html
done

# Clean up srcSet and sizes attributes as they might have leftover garbage if they were modified partially
perl -pi -e 's/srcSet="[^"]*"//g' index.html
perl -pi -e 's/imageSrcSet="[^"]*"//g' index.html
perl -pi -e 's/sizes="[^"]*"//g' index.html
perl -pi -e 's/imageSizes="[^"]*"//g' index.html

# Remove next.js scripts
perl -pi -e 's|<script src="/_next[^>]*></script>||g' index.html
perl -pi -e 's|<link rel="preload" as="script"[^>]*>||g' index.html

# Add custom script
perl -pi -e 's|</body>|<script src="script.js"></script></body>|' index.html

echo "Done!"
