# Footer customization

Configure the footer through `extra` in `mkdocs.yml`.

## Made with
Set `extra.made_with` to `true` for the default footer credits, `false` to hide them, or a string for your own text. Omitting the key also hides the credits.

```yaml
extra:
    made_with: true # or false
    # or
    made_with: Made with Love!
```

## Version
Set `extra.version` to show a linked version label in the footer.
```yaml
extra:
    version:
        name: v1.0.4
        link: https://github.com/aasmpro/gruvdoc/releases/tag/v1.0.4
```

## License
Set `extra.license` to show a linked license label in the footer.
```yaml
extra:
    license:
        name: MIT
        link: https://github.com/aasmpro/gruvdoc/blob/master/LICENSE
```

## Social links

Use Material's `extra.social` setting to add icon links. GruvDoc places them before the copyright area.

```yaml
extra:
    social:
        - icon: fontawesome-brands-github
          link: https://github.com/aasmpro/gruvdoc
```
