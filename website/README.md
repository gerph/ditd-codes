# The DITD codes web site

Builds the site for [ditd-codes.org](https://ditd-codes.org): the front page,
the project's documents, and a page for each of the 256 possible codes, such
as `/HJAA`. The result is static files, for any web server.

## Building

Python 3.10 or later is needed.

```bash
pip install -r requirements.txt

# For the web server
./build.py

# To open output/index.html from the disc, without a web server
./build.py --preview
```

The site is written to `output`, which is replaced each time.

## Changing the site

| To change | Edit |
|-----------|------|
| The specification and other documents | The Markdown files in `docs` and `trials` |
| What each letter means on a code's page | `codes.py` |
| The front page and the layout of the others | `templates` |
| The appearance | `static/style.css` |
| The web site's own code, at the foot of each page | `SITE_CODE` in `build.py` |
| The picture shown when a page is shared | `card.html`, then save it as `static/share.png` at 1200 by 630 pixels, in full colour |
| The icon | `static/favicon.svg`, then make `favicon.ico` (16, 32 and 48 pixels) and `apple-touch-icon.png` (180 pixels) from it |

A new document needs an entry in `DOCUMENTS` in `build.py`. The build stops if
a document links to a file which does not exist.

## Testing

Node.js is needed as well, to test the CloudFront function.

```bash
python3 -m pytest tests
```

## Uploading

The site is kept in an S3 bucket, behind CloudFront. `upload.sh` builds it,
copies it to the bucket and clears CloudFront's cache. It needs the `aws`
command, with credentials, and the names of both:

```bash
DITD_SITE_BUCKET=bucket DITD_SITE_DISTRIBUTION=id ./upload.sh
```

CloudFront runs `cloudfront/router.js` on each request. It finds the page for
an address, sends one typed in lower case to the right page, and sends the
site's other domain names to this one. The function is installed with the
rest of the AWS configuration, which is not in this repository, and not by
`upload.sh`.

## Licence

The site is under the project's [MIT licence](../LICENSE), except for the robot
in `templates/robot.svg`. It is
"[Question](https://thenounproject.com/term/question/5230277)" by Iconiqu from
Noun Project, under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
Keep the credit on any page which shows it.
