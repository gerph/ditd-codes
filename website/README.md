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
| The icon | `static/favicon.svg`, then make `favicon.ico` (16, 32 and 48 pixels) and `apple-touch-icon.png` (180 pixels) from it |

A new document needs an entry in `DOCUMENTS` in `build.py`. The build stops if
a document links to a file which does not exist.

## Testing

```bash
python3 -m pytest tests
```

## Uploading

`upload.sh` builds the site and copies it to the web server with `scp`. Set
`DITD_SITE_TARGET` to the destination:

```bash
DITD_SITE_TARGET=user@host.example:directory ./upload.sh
```

It replaces files, but does not remove a page which is no longer part of the
site.

On Apache, the `.htaccess` file sends an address typed in lower case to the
right page, which needs `mod_rewrite`. The rest of the site works on any
server.

## Licence

The site is under the project's [MIT licence](../LICENSE), except for the robot
in `templates/robot.svg`. It is
"[Question](https://thenounproject.com/term/question/5230277)" by Iconiqu from
Noun Project, under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
Keep the credit on any page which shows it.
