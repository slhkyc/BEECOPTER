use strict;
use warnings;
use File::Basename;
use File::Path qw(make_path);

sub uri_unescape {
    my $str = shift;
    $str =~ s/%([0-9A-Fa-f]{2})/chr(hex($1))/eg;
    return $str;
}

my $base_url = 'https://beecopter.com.tr';
my $assets_dir = 'assets';
make_path($assets_dir) unless -d $assets_dir;

# Start with a list of known pages. We can add more if we find them.
my @pages = (
    '/',
    '/hizmetler',
    '/yapilan-isler',
    '/store',
    '/teknik-servis',
    '/iletisim',
    '/hakkimizda',
    '/referanslar',
    '/sss',
    '/gizlilik',
    '/kullanim-sartlari'
);

my %seen_images;

foreach my $page (@pages) {
    print "Processing page: $page\n";
    
    my $fetch_url = $page eq '/' ? $base_url : "$base_url$page";
    my $html = `curl -sL "$fetch_url"`;
    
    # 1. Extract and download images
    while ($html =~ /_next\/image\?url=([^&"'\s]+)/g) {
        my $encoded_url = $1;
        
        my $decoded = uri_unescape($encoded_url);
        $decoded = uri_unescape($decoded);
        
        my $filename = basename($decoded);
        my $safename = $filename;
        $safename =~ s/ /_/g;
        
        if (!$seen_images{$encoded_url}) {
            $seen_images{$encoded_url} = $safename;
            
            if (!-f "$assets_dir/$safename" || -s "$assets_dir/$safename" == 11657) {
                print "  Downloading $decoded to $safename...\n";
                my $curl_url = "$base_url$decoded";
                $curl_url =~ s/ /%20/g; 
                system("curl -sL \"$curl_url\" > \"$assets_dir/$safename\"");
            }
        }
        
        my $escaped_url = quotemeta($encoded_url);
        # Since we use absolute paths for assets (e.g. /assets/), it will work from any subpage.
        # Wait! It's better to use an absolute root path `/assets/safename` if we assume it's hosted at root.
        # We'll use `/assets/$safename` to ensure subpages like /hizmetler/index.html load them correctly.
        $html =~ s/\/_next\/image\?url=$escaped_url[^&"'\s]*(?:&[^&"'\s]*)*|assets\/$safename/\/assets\/$safename/g;
    }
    
    # 2. Fix CSS path
    $html =~ s/href="\/_next\/static\/chunks\/95a972498f5a75ee\.css"/href="\/style.css"/g;
    $html =~ s/href="style\.css"/href="\/style.css"/g;
    
    # 3. Clean up Next.js specific things
    $html =~ s/srcSet="[^"]*"//g;
    $html =~ s/imageSrcSet="[^"]*"//g;
    $html =~ s/sizes="[^"]*"//g;
    $html =~ s/imageSizes="[^"]*"//g;
    $html =~ s/<script src="\/_next[^>]*><\/script>//g;
    $html =~ s/<link rel="preload" as="script"[^>]*>//g;
    
    # 4. Add our script
    # Ensure it's root relative
    $html =~ s/<\/body>/<script src="\/script.js"><\/script><\/body>/;
    
    # 5. Fix internal links to have trailing slashes if they don't, or just leave them.
    # Since we create a directory for each page with an index.html, `<a href="/hizmetler">` works natively!
    
    # 6. Save the HTML file
    my $save_path;
    if ($page eq '/') {
        $save_path = 'index.html';
    } else {
        # remove leading slash
        my $rel_path = substr($page, 1);
        make_path($rel_path) unless -d $rel_path;
        $save_path = "$rel_path/index.html";
    }
    
    open(my $fh, '>', $save_path) or die $!;
    print $fh $html;
    close($fh);
}

print "Full site replication done!\n";
