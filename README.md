<div align="center">

<img alt="ArchiveTune Icon Pack" src="ArchiveTune-icons-sheet.png" width="100%">

# ArchiveTune Brand Assets

**Official brand assets for ArchiveTune — logos, icons, badges, and banners.**

<p>
<<<<<<< HEAD
  <a href="https://github.com/ArchiveTune/brand"><img alt="Icons: 29" src="v1/badges/split/icons-light.svg" height="32"></a>
  <a href="https://github.com/ArchiveTune/brand"><img alt="Authors: 10" src="v1/badges/split/authors-light.svg" height="32"></a>
  <a href="https://github.com/ArchiveTune/brand"><img alt="License: CC BY-SA 4.0" src="v1/badges/split/license-light.svg" height="32"></a>
  <a href="https://github.com/ArchiveTune/brand"><img alt="Format: SVG" src="v1/badges/split/format-light.svg" height="32"></a>
=======
  <a href="https://github.com/am-abdulmueed/archivetune-brand"><img alt="Icons: 29" src="v1/badges/split/icons-light.svg" height="32"></a>
  <a href="https://github.com/am-abdulmueed/archivetune-brand"><img alt="Authors: 10" src="v1/badges/split/authors-light.svg" height="32"></a>
  <a href="https://github.com/am-abdulmueed/archivetune-brand"><img alt="License: CC BY-SA 4.0" src="v1/badges/split/license-light.svg" height="32"></a>
  <a href="https://github.com/am-abdulmueed/archivetune-brand"><img alt="Format: SVG" src="v1/badges/split/format-light.svg" height="32"></a>
>>>>>>> 3df6480 (Fix Copy code snippet to use own repo icon URLs)
</p>

<p>
  <a href="https://github.com/koiverse"><img alt="Get ArchiveTune" src="v1/badges/pill/get-app-light.svg" height="32"></a>
<<<<<<< HEAD
  <a href="https://github.com/ArchiveTune/brand"><img alt="Get the icon pack" src="v1/badges/pill/get-icons-light.svg" height="32"></a>
  <a href="https://github.com/ArchiveTune/brand"><img alt="Submit your icon" src="v1/badges/pill/submit-icon-light.svg" height="32"></a>
  <a href="https://github.com/ArchiveTune/brand"><img alt="View source" src="v1/badges/pill/view-source-light.svg" height="32"></a>
=======
  <a href="https://github.com/am-abdulmueed/archivetune-brand"><img alt="Get the icon pack" src="v1/badges/pill/get-icons-light.svg" height="32"></a>
  <a href="https://github.com/am-abdulmueed/archivetune-brand"><img alt="Submit your icon" src="v1/badges/pill/submit-icon-light.svg" height="32"></a>
  <a href="https://github.com/am-abdulmueed/archivetune-brand"><img alt="View source" src="v1/badges/pill/view-source-light.svg" height="32"></a>
>>>>>>> 3df6480 (Fix Copy code snippet to use own repo icon URLs)
</p>

</div>

---

## Overview

This repository holds the **ArchiveTune brand assets** — the icon pack, ready-to-use
badges, tiles, and banners, plus the tooling that generates all of them from a single
set of source SVGs.

Every asset ships in **light** and **dark** themes, most in both a **static** and an
**animated** variant, and everything is drawn as clean, scalable **SVG** (512 px PNG
exports are provided for the icons as well).

- **Icons:** 29
- **Authors:** 10
- **Format:** SVG (+ 512 px PNG)
- **License:** [CC BY-SA 4.0](LICENSE)

---

## Contents

| Folder | What |
| --- | --- |
| `v1/icons/` | Static SVG, animated SVG, 512px PNG |
| `v1/badges/pill`, `split`, `tile` | Buttons, info chips, tiles (light, dark, animated) |
| `v1/banners/` | README and social banners |
| `v1/manifest.json` | Index of every SVG |
| `originals/` | Source icons and metadata |
| `tools/` | Generator: `sh tools/setup.sh && python tools/build.py` |

Open `index.html` for the full gallery of every badge, tile, banner, and icon.

---

## Preview

<img alt="ArchiveTune social banner" src="v1/banners/archivetune-social-dark.svg" width="100%">

Browse the complete, always-up-to-date gallery by opening [`index.html`](index.html)
locally, or view it on the published site.

---

## Usage

### Badges

Use the raw asset URLs so the badges render anywhere on GitHub.

```markdown
<<<<<<< HEAD
<a href="https://github.com/koiverse"><img alt="Get ArchiveTune" src="https://raw.githubusercontent.com/ArchiveTune/brand/main/v1/badges/pill/get-app-light.svg" height="32"></a>
<a href="https://github.com/ArchiveTune/brand"><img alt="Get the icon pack" src="https://raw.githubusercontent.com/ArchiveTune/brand/main/v1/badges/pill/get-icons-light.svg" height="32"></a>
=======
<a href="https://github.com/koiverse"><img alt="Get ArchiveTune" src="https://raw.githubusercontent.com/am-abdulmueed/archivetune-brand/main/v1/badges/pill/get-app-light.svg" height="32"></a>
<a href="https://github.com/am-abdulmueed/archivetune-brand"><img alt="Get the icon pack" src="https://raw.githubusercontent.com/am-abdulmueed/archivetune-brand/main/v1/badges/pill/get-icons-light.svg" height="32"></a>
>>>>>>> 3df6480 (Fix Copy code snippet to use own repo icon URLs)
```

### Icons

```markdown
<<<<<<< HEAD
<img src="https://raw.githubusercontent.com/ArchiveTune/brand/main/v1/icons/aurora_am_abdulmueed.svg" alt="Aurora by am-abdulmueed" width="128">
=======
<img src="https://raw.githubusercontent.com/am-abdulmueed/archivetune-brand/main/v1/icons/aurora_am_abdulmueed.svg" alt="Aurora by am-abdulmueed" width="128">
>>>>>>> 3df6480 (Fix Copy code snippet to use own repo icon URLs)
```

### Banners

```markdown
<<<<<<< HEAD
<img src="https://raw.githubusercontent.com/ArchiveTune/brand/main/v1/banners/archivetune-social-dark.svg" width="100%">
=======
<img src="https://raw.githubusercontent.com/am-abdulmueed/archivetune-brand/main/v1/banners/archivetune-social-dark.svg" width="100%">
>>>>>>> 3df6480 (Fix Copy code snippet to use own repo icon URLs)
```

Swap `-light` for `-dark` to change themes, and append `-animated` before the file
extension (e.g. `archivetune-light-animated.svg`) to use the animated variant.

---

## Contributing

Add the SVG to `originals/svg/`, add its entry to `originals/metadata.json`, then run
`python tools/build.py`. See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

---

## Attribution

Icons belong to their respective contributors (see [`originals/metadata.json`](originals/metadata.json)),
licensed CC BY-SA 4.0. When you share an icon or a modified version, credit its author
as described in the [LICENSE](LICENSE):

```
"[ICON NAME]" by [AUTHOR], from ArchiveTune Icon Pack,
licensed under CC BY-SA 4.0. Changes: [DESCRIPTION OR "none"].
```

The bundled Poppins font is under the SIL Open Font License.

---

<div align="center">

Designed by [am-abdulmueed](https://am.abdulmueed.github.io)

</div>
