# miA

ZIP-Datei hochladen, und die Website geht automatisch online:
**https://einfachentenfutter-max.github.io/miA/**

## Einmalig einrichten

Unter [Settings → Pages](https://github.com/einfachentenfutter-max/miA/settings/pages)
bei **Source** die Option **GitHub Actions** auswählen.

## Website hochladen

1. [Upload-Seite öffnen](https://github.com/einfachentenfutter-max/miA/upload/main)
2. ZIP-Datei hineinziehen und auf **Commit changes** klicken.
3. Kurz warten. Den Fortschritt zeigt der Tab
   [Actions](https://github.com/einfachentenfutter-max/miA/actions).

Zum Aktualisieren einfach eine neue ZIP hochladen. Es gilt immer die zuletzt hochgeladene.

## Gut zu wissen

- Die ZIP braucht eine `index.html`. Sie darf auch in einem Unterordner liegen.
- Über die GitHub-Webseite sind höchstens 25 MB pro Datei möglich.
- Es laufen nur statische Websites (HTML, CSS, JavaScript), kein PHP und keine Datenbank.
- Links innerhalb der Website müssen relativ sein: `css/style.css` statt `/css/style.css`.
- Alles in der ZIP ist öffentlich, auch ältere Versionen. Keine Passwörter hochladen.
