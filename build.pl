use strict;
use warnings;
use File::Basename;
use MIME::Base64;
# Basic URI unescape since URI::Escape might not be installed
sub uri_unescape {
    my $str = shift;
    $str =~ s/%([0-9A-Fa-f]{2})/chr(hex($1))/eg;
    return $str;
}

my $base_url = 'https://beecopter.com.tr';
my $assets_dir = 'assets';
mkdir $assets_dir unless -d $assets_dir;

# 1. Download original HTML
system("curl -sL $base_url > index.html");

open(my $fh, '<', 'index.html') or die $!;
my $html = do { local $/; <$fh> };
close($fh);

# 2. Extract and download images
my %seen;
while ($html =~ /_next\/image\?url=([^&"'\s]+)/g) {
    my $encoded_url = $1;
    next if $seen{$encoded_url}++;
    
    # decode double encoding
    my $decoded = uri_unescape($encoded_url);
    $decoded = uri_unescape($decoded); # Sometimes %2520 -> %20 -> ' '
    
    my $filename = basename($decoded);
    my $safename = $filename;
    $safename =~ s/ /_/g;
    
    print "Downloading $decoded to $safename...\n";
    
    # Make sure we don't redownload unnecessarily if the size is > 20000 bytes
    if (!-f "$assets_dir/$safename" || -s "$assets_dir/$safename" == 11657) {
        # Note: the decoded path usually starts with /
        # But wait, curl needs proper url encoding for spaces!
        my $curl_url = "$base_url$decoded";
        $curl_url =~ s/ /%20/g; 
        system("curl -sL \"$curl_url\" > \"$assets_dir/$safename\"");
    }
    
    # Replace in HTML
    # We must escape special regex chars in $encoded_url
    my $escaped_url = quotemeta($encoded_url);
    $html =~ s/\/_next\/image\?url=$escaped_url[^&"'\s]*(?:&[^&"'\s]*)*|assets\/$safename/assets\/$safename/g;
}

# 3. Clean up Next.js specific things
$html =~ s/srcSet="[^"]*"//g;
$html =~ s/imageSrcSet="[^"]*"//g;
$html =~ s/sizes="[^"]*"//g;
$html =~ s/imageSizes="[^"]*"//g;
$html =~ s/<script src="\/_next[^>]*><\/script>//g;
$html =~ s/<link rel="preload" as="script"[^>]*>//g;
$html =~ s/href="\/_next\/static\/chunks\/95a972498f5a75ee\.css"/href="style.css"/g;

# 4. Add our script
$html =~ s/<\/body>/<script src="script.js"><\/script><\/body>/;

open($fh, '>', 'index.html') or die $!;
print $fh $html;
close($fh);

print "Done!\n";
