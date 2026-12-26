# samsonhu.com

My landing page at https://www.samsonhu.com/. Every push to `main` publishes it.

- `page.yml`: the text and links on the page
- `templates/`: the page, the contact card, and the 404 page that redirects home
- `static/`: styles, icons, and `og.png`, the picture shown when the page is shared
- `build.py`: puts them together into `dist/`

To preview it:

```sh
pip install -r requirements.txt
python build.py
python -m http.server -d dist
```

The email address is stored scrambled so bots can't read it. To change it, run this and paste the result into `email_code` in `page.yml`:

```sh
python3 -c "import base64; print(base64.b64encode(input('Email: ')[::-1].encode()).decode())"
```

The design is adapted from [Tapvio](https://github.com/mafzalkalwardev/tapvio), used under the MIT License.
