# ABN Car Rental

Single-page car rental website for ABN Car Rental, Addis Ababa.

- `index.html` is the site template (HTML, CSS and JavaScript in one file).
- `img/` holds the car photos.
- `build.py` builds the publishable site into `dist/` using the admin password from `.env`.

## Admin password

The admin password lives only in a local `.env` file, which is git-ignored and never committed.

1. Copy `.env.example` to `.env` and set `ADMIN_PASSWORD` (12 characters or more).
2. Run `python3 build.py`.
3. Publish the contents of `dist/`.

The build turns the password into a salted PBKDF2-SHA256 check value and puts only that value into `dist/index.html`. The password itself is never written into the page or the repository. A browser page cannot read a `.env` file at run time, so the check value has to ship with the built page. Real access to customer data is protected by the claude.ai sign-in and the database rules, not by this password alone.

To change the password, edit `.env` and build and publish again.

The page was built as a Claude artifact. Its shared booking storage works only there; when opened elsewhere, bookings are saved in the visitor's own browser.
