# Ognjen Radaković: website

A one-page website: `index.html` and the photo `ognjen.jpg`. There is nothing to install and nothing to build. This was made as an idea for you, Ognjen. It is yours: change it, publish it or throw it away.

## See it
Double-click `index.html` and it opens in your browser. A copy is online at https://cicaca1.github.io/ognjen-radakovic/

## Hand it to your AI agent
Give your agent this folder and say what you want changed. Everything it needs to know is below.

## How the page is put together
- **Texts.** English is written directly in the page. Norwegian and Serbian are in the list called `T` in the script at the bottom of `index.html`. Every text has a key (`data-i18n="..."`). When you change or add a text, do it in all three languages, under the same key.
- **Language.** The page opens in the visitor's browser language (Norwegian or Serbian), otherwise English. Add `?lang=no`, `?lang=sr` or `?lang=en` to the address to see one.
- **Email.** There is none on the page, as you asked. To add one, fill in `EMAIL` at the top of the script; the email row and button then appear by themselves.
- **LinkedIn.** `LINKEDIN` at the top of the script.
- **Photo.** Replace `ognjen.jpg` with another portrait (taller than wide, 4:5). It is your LinkedIn photo with the "open to work" ring removed. Nothing in it is AI-drawn.
- **The example sheet.** The price comparison at the top uses made-up figures and says so. If you change a number, change the others so the sum is still right.

## Before it becomes your real site
1. **Remove one line.** Near the top of `index.html` is `<meta name="robots" content="noindex">`. It hides this preview from Google. Delete it when the page goes live, or nobody will find you.
2. **Read the Norwegian and the Serbian yourself.** They were written and checked by AI, not by a native speaker.
3. **Check the promises.** The page says, in your name: the review and the offer are free; there is no obligation; the share is agreed before you start; nothing is owed after the first year; what a customer sends you is used only to get them a better offer; you are open to sales work for other companies. Change anything that is not how you want to work.
4. **Left out on purpose:** the size of your share, the names of companies you work with, and results or numbers you do not have yet. Add them when you have them and are allowed to.

## Putting it online
You already use Vercel. Put `index.html` and `ognjen.jpg` in your project in place of the current files and deploy as you did before. Your agent can do this for you.

## Ideas for later
- If Norwegian customers matter most, make Norwegian the text written in the page (and English a translation), so Google and link previews show Norwegian.
- Host the fonts with the site instead of loading them from Google.
- A real example with real numbers, once you have done your first deal, is worth more than everything else on the page.
