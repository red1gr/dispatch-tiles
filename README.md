# GTA V Map Dispatch Tiles

Pre-generated 256×256 JPEG tiles of the Grand Theft Auto V map, in XYZ (slippy map) layout for Leaflet and similar viewers.

## Styles

| Folder          | Style                          | Zoom | Tiles |
| --------------- | ------------------------------ | ---- | ----- |
| `styleSatelite` | Satellite imagery              | 0–5  | 1,365 |
| `styleAtlas`    | Road atlas                     | 0–5  | 1,365 |
| `styleGrid`     | Coordinate grid with red axes  | 0–5  | 1,365 |

`styleAtlas/empty.jpg` is an extra tile outside the zoom folders.

## Layout

```
<style>/{z}/{x}/{y}.jpg
```

Zoom level `z` has 2^z × 2^z tiles. At zoom 5 the map is 8192×8192 pixels.

## Leaflet example

The game map is not a real-world projection, so use `L.CRS.Simple`:

```js
const bounds = [[-256, 0], [0, 256]];
const map = L.map('map', { crs: L.CRS.Simple, minZoom: 0, maxZoom: 5 });

L.tileLayer('https://<host>/styleAtlas/{z}/{x}/{y}.jpg', {
    maxNativeZoom: 5,
    noWrap: true,
    bounds: bounds
}).addTo(map);

map.fitBounds(bounds);
```

Replace `<host>` with wherever you serve the tiles, and `styleAtlas` with the style you want.

## Disclaimer

This is an unofficial collection of tiles derived from publicly available game map references. Grand Theft Auto V, its maps and related intellectual property belong to Rockstar Games and their respective rights holders. This project is not affiliated with or endorsed by Rockstar Games or Take-Two Interactive.
