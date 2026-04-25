use strict;
use warnings;
use File::Basename;

my $html_file = 'index.html';
open(my $fh, '<', $html_file) or die $!;
my $html = do { local $/; <$fh> };
close($fh);

# Find all assets/ paths in HTML and their corresponding original encoded URLs
# Actually, the easiest way is to look at the original index.html.
# But since index.html is already modified to have src="assets/...", the original URLs are gone from index.html!
