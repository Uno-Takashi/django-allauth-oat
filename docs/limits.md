# Limits

- **No switch between light and dark on the page.** The theme has no script. `COLOR_SCHEME` sets one look for all
  visitors.
- **E-mails** are those of allauth.
- **The pages of allauth's headless mode** are your own, so the theme has nothing to do there.
- **Logos of providers** come from [Simple Icons](https://simpleicons.org). Brands that do not allow it, such as
  Microsoft and LinkedIn, have their name only.
- **Forms with widgets of other packages**: text fields, selects, checkboxes and files have the look of Oat UI. A
  widget with markup of its own needs its own stylesheet, for example in `STYLESHEETS`.
- **The menu of an account** has the ghost buttons of Oat. Its sidebar needs a page that is built around it.

Some colours differ from Oat UI, because text needs a contrast of 4.5 to be read easily:

- Coloured words on a tint of their colour are a little darker, and lighter in dark mode.

Tested are the engines of Chrome, Firefox and Safari in their current versions on Linux. The stylesheets use
`light-dark()`, `color-mix()`, relative colours and `:has()`, which browsers have since September 2024.
