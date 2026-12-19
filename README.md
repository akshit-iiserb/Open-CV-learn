# OpenCV Basics — Revision Notes

Quick reference for every function used (and commented out) in `Open-CV-learn` (`import cv2 as cv` and `from PIL import Image`).

---

## Things to Always Remember

- **`cv.imread()` always returns a 3-channel BGR image by default** — even for grayscale files (duplicated into 3 channels) or PNGs with transparency (alpha channel dropped). Use flags to change it.
- **Channel order is BGR, not RGB** — `(0, 0, 255)` is **red**, `(255, 255, 0)` is **cyan** (not yellow).
- **Coordinate order flips depending on what you use:**
  - `img.shape` & NumPy slicing/cropping → **`(height, width)` / `[y, x]`**
  - `cv.resize()` & all drawing functions → **`(width, height)` / `(x, y)`**
- **`cv.imwrite()` does not create folders** — it silently returns `False` if the folder doesn't exist.
- **Drawing functions edit `img` in-place** (and also return it). Use `img.copy()` if you need the original.
- **`cv.erode()` shrinks white regions; `cv.dilate()` expands white regions** (not the other way around).
- **Grayscale returns a 2D array `(h, w)`**, not `(h, w, 1)`.
- **Pillow (`PIL`) uses RGB, not BGR** — convert with `cv.COLOR_BGR2RGB` before `Image.fromarray()` on color images (single-channel masks are fine as-is).
- **`getbbox()` returns `(x1, y1, x2, y2)`** while **`cv.boundingRect()` returns `(x, y, w, h)`**.

---

## 1. Reading, Showing & Saving Images

### `cv.imread(path, flag)`
Reads an image from disk as a NumPy array (`uint8`).
- Default (`cv.IMREAD_COLOR`) **always returns 3 channels (BGR)**: shape `(h, w, 3)`.
- `cv.IMREAD_GRAYSCALE` (or `0`) → 1-channel 2D array, shape `(h, w)`.
- `cv.IMREAD_UNCHANGED` (or `-1`) → keeps original channels (e.g., alpha in a 4-channel PNG).
- **Caveat:** If the path is wrong or the file can't be read, it returns `None` (no error raised) — always check `if img is None:`.

### `img.shape` *(commented out in `colorspace()`)*
- Color image: `(height, width, channels)` — e.g. `(300, 300, 3)`.
- Grayscale image: `(height, width)`.

### `cv.imshow(window_name, img)`
Displays an image in a window.
- **Caveat:** Always follow it with `cv.waitKey()`, otherwise the window won't draw properly or closes right away.
- Expects `uint8` values in `0–255` (or floats in `0.0–1.0`).

### `cv.waitKey(delay_ms)`
Waits for a keyboard event.
- `cv.waitKey(0)` → waits forever until any key is pressed.
- `cv.waitKey(25)` → waits up to 25 ms, returns `-1` if no key is pressed.
- **Caveat:** Mask with `& 0xFF` when comparing keys (`cv.waitKey(25) & 0xFF == ord("q")`) so modifier/NumLock bits don't break the check. (Use bitwise `&`, not Python `and`.)

### `cv.destroyAllWindows()`
Closes all OpenCV windows. Always include `()`.

### `cv.imwrite(path, img)`
Saves an image; file format is picked from the extension (`.jpg`, `.png`, etc.).
- **Caveats:**
  - Silently returns `False` if the output directory doesn't exist — run `os.makedirs(..., exist_ok=True)` first.
  - Returns `True` on success, `False` on failure.
  - Expects BGR order for 3-channel color images.

---

## 2. Reading Video & Webcam

```python
vid = cv.VideoCapture(path)  # or 0 for default webcam
if not vid.isOpened():
    raise RuntimeError("Could not open video")

while True:
    success, frame = vid.read()
    if not success:
        break
    cv.imshow("frame", frame)
    if cv.waitKey(25) & 0xFF == ord("q"):
        break

vid.release()
cv.destroyAllWindows()
```

- **`cv.VideoCapture(path_or_index)`** — opens a video file path or camera index (`0`).
- **`vid.read()`** — returns `(success, frame)`. At the end of a video (or on failure), `success` is `False` and `frame` is `None`.
- **`vid.release()`** — frees the file/camera handle. Always call this (along with `cv.destroyAllWindows()`).
- **Caveat:** `cv.waitKey(delay_ms)` roughly controls playback speed (`delay_ms ≈ round(1000 / fps)`). `waitKey(1)` plays as fast as possible.

---

## 3. Resizing, Cropping & Flipping

### `cv.resize(img, (width, height), interpolation=...)`
Resizes an image and returns a **new** array.
- **Caveat:** Size is **`(width, height)`**, opposite of `img.shape` which is `(height, width)`.
- Passing fixed numbers like `(300, 300)` ignores aspect ratio and stretches non-square images.
- Optional `interpolation`: default `cv.INTER_LINEAR`; `cv.INTER_AREA` works well for shrinking, `cv.INTER_CUBIC` for enlarging.

### Cropping (NumPy slicing)
```python
cropped = img[y1:y2, x1:x2]  # [row_start:row_end, col_start:col_end]
```
- **Caveats:**
  - Order is **`[y, x]`** (height first, width second). Start is inclusive, end is exclusive.
  - Returns a **view** (shares memory with `img`), so editing `cropped` also edits `img` — use `.copy()` to separate them.
  - Out-of-bounds slicing doesn't error; it clips (or gives an empty array if `y1 >= y2` or `x1 >= x2`, which breaks `cv.imwrite`).

### `cv.flip(img, flipCode)`
Flips an image and returns a **new** array.
- `flipCode = 1` (or any `> 0`) → **horizontal** flip (mirror view — great for webcams).
- `flipCode = 0` → **vertical** flip (top ↔ bottom).
- `flipCode = -1` (or any `< 0`) → **both** axes (180° rotation).
- **Caveat:** Call `cv.flip()` **before** drawing text/boxes or computing masks — drawing text first mirrors the letters backwards.

---

## 4. Color Spaces

### `cv.cvtColor(img, code)`
Converts an image from one color space to another.
- **`BGR`** — OpenCV default, 3 channels `(h, w, 3)`.
- **`RGB`** — `cv.COLOR_BGR2RGB`, swaps B and R, 3 channels `(h, w, 3)` (needed for `matplotlib`).
- **`GRAY`** — `cv.COLOR_BGR2GRAY`, 1 channel **2D array** `(h, w)`.
- **`HSV`** — `cv.COLOR_BGR2HSV`, Hue / Saturation / Value, 3 channels `(h, w, 3)` (great for color/object detection).
- **Caveats:**
  - In OpenCV HSV, **Hue is `0–179`** (not `0–360`); S and V are `0–255`.
  - Calling `cv.COLOR_BGR2GRAY` on an already-grayscale (2D) image raises an error.

---

## 5. Blurring

Reduces noise at the cost of losing fine detail. Bigger kernel size → stronger blur. All return a **new** image.

| Function | How it works | Kernel rule | Best for |
| --- | --- | --- | --- |
| `cv.blur(img, (k1, k2))` *(commented out)* | Simple average of neighbors | Positive ints (even/odd, equal/unequal all OK) | Fastest simple blur |
| `cv.GaussianBlur(img, (k1, k2), sigmaX)` *(commented out)* | Weighted average (closer pixels weigh more) | **Positive odd ints** (can be unequal) | Default general smoothing & pre-Canny |
| `cv.medianBlur(img, k)` | Picks middle value in `k × k` window | **Single positive odd int** (use `>= 3`; `1` is a no-op) | Salt-and-pepper noise (pure black/white specks) while keeping edges sharper |

- In `cv.GaussianBlur`, `sigmaX=0` auto-calculates the Gaussian standard deviation from the kernel size.
- **Caveat:** For `cv.medianBlur` with `k > 5`, only `uint8` images are supported (`float32`/`uint16` fail).

---

## 6. Thresholding (Image Segmentation)

Converts a grayscale image into a binary (black-and-white) image by comparing pixel brightness (`0–255`) against a cutoff.

### `cv.threshold(img_gray, thresh, maxval, type)` — Simple (Global)
Uses one fixed cutoff for the whole image.
```python
retval, img_thresh = cv.threshold(img_gray, 150, 255, cv.THRESH_BINARY)
```
- Returns a tuple **`(retval, dst)`** — `retval` is a float giving the threshold actually used.
- Common types:
  - `cv.THRESH_BINARY`: `pixel > thresh` → `maxval`, else `0`.
  - `cv.THRESH_BINARY_INV`: `pixel > thresh` → `0`, else `maxval` (useful when dark objects sit on a white background, e.g. before `findContours`).
- **Caveats:**
  - Comparison is strictly `>` (`pixel == thresh` gets `0` in `THRESH_BINARY`).
  - Always pass a **grayscale** image — passing BGR thresholds each channel separately and produces colored blobs.
  - No minimum-value parameter (anything failing goes to `0`; use NumPy if you need a custom floor).
  - Fails under uneven lighting or shadows → use `cv.adaptiveThreshold()`.

### `cv.adaptiveThreshold(img_gray, maxValue, adaptiveMethod, thresholdType, blockSize, C)`
Computes a **local** cutoff for each pixel from its `blockSize × blockSize` neighborhood minus constant `C`. Works well for uneven lighting, shadows, and documents.
```python
img_adaptive = cv.adaptiveThreshold(
    img_gray, 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C, cv.THRESH_BINARY, 21, 10
)
```
- Methods:
  - `cv.ADAPTIVE_THRESH_GAUSSIAN_C`: weighted average of neighborhood (Gaussian weights).
  - `cv.ADAPTIVE_THRESH_MEAN_C` *(commented out)*: simple average of neighborhood.
- **Caveats:**
  - Returns **only the image** (no `retval` tuple, unlike `cv.threshold`).
  - **Must be single-channel `uint8` grayscale** — raises an error on 3-channel BGR.
  - `blockSize` **must be an odd integer > 1** (e.g. `11`, `21`).
  - `thresholdType` can only be `cv.THRESH_BINARY` or `cv.THRESH_BINARY_INV`.
  - Higher `C` lowers the local cutoff (more white pixels in `THRESH_BINARY`).

---

## 7. Edge Detection & Morphology

### `cv.Canny(img, threshold1, threshold2)`
Finds sharp brightness jumps and outputs a **2D single-channel binary edge map** (`uint8`, `0` or `255`).
- `threshold1` (lower): lower it to connect broken/dashed edge gaps; raise it to trim weak stray branches.
- `threshold2` (upper): raise it to reduce clutter (keep only strong edges); lower it to catch faint objects.
- **Caveats:**
  - Works on BGR directly, but blurring slightly (e.g. `GaussianBlur`) and converting to grayscale first helps cut noise.
  - Always outputs a 2D array `(h, w)`.

### `cv.erode(img, kernel, iterations=1)` & `cv.dilate(img, kernel, iterations=1)` *(commented out)*
Used on binary images (e.g. edges or masks) to clean up borders. Both act on **white (`255`) pixels**.
- **`cv.dilate`** — **expands / thickens** white regions (bridges small gaps, fills tiny holes).
- **`cv.erode`** — **shrinks / thins** white regions (removes tiny white noise specks).
- `kernel` is the neighborhood shape, e.g. `np.ones((3, 3), np.uint8)` (or `None` for a default `3 × 3`).
- *(Note: the comment in `loader.py` line 176 had `erode` and `dilate` swapped — the definitions above are the actual OpenCV behavior.)*

---

## 8. Drawing Shapes & Text

**Shared caveats for all drawing functions:**
- Modify **`img` in-place** (and return it) — call `img.copy()` to preserve the original.
- Coordinates are **`(x, y)`** integers (opposite of NumPy `[y, x]`).
- `color` is **BGR** on 3-channel images (on grayscale, only the first value is used).
- Drawing outside image bounds does not error — it just gets clipped.

| Function | Signature | Key caveats |
| --- | --- | --- |
| `cv.line` | `cv.line(img, pt1, pt2, color, thickness)` | **`thickness` must be > 0.** Passing `-1` raises an error! *(Note: `loader.py` line 188 currently passes `-1`.)* |
| `cv.rectangle` | `cv.rectangle(img, pt1, pt2, color, thickness)` | `pt1`, `pt2` are any two opposite corners (usually top-left, bottom-right). Any negative `thickness` (e.g. `-1`) fills it solidly — all negative values look identical. |
| `cv.circle` | `cv.circle(img, center, radius, color, thickness)` | `radius` is in pixels (`>= 0`). Negative `thickness` (e.g. `-1`) fills the circle. |
| `cv.putText` | `cv.putText(img, text, org, fontFace, fontScale, color, thickness=1)` | **`org` is the bottom-left corner** of the text (not top-left — `(0, 0)` draws off the top). `thickness=-1` does **not** fill text (it behaves like `1`). Only ASCII renders cleanly; `\n` isn't wrapped automatically. |

- Font used: `cv.FONT_HERSHEY_SIMPLEX` (OpenCV includes several Hershey fonts).
- `fontScale` is a float multiplier for the font's base size.

---

## 9. Contours

```python
img_gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
ret, thresh = cv.threshold(img_gray, 127, 255, cv.THRESH_BINARY_INV)
contours, hierarchy = cv.findContours(thresh, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)

for cnt in contours:
    if cv.contourArea(cnt) > 200:  # optional noise filter
        x, y, w, h = cv.boundingRect(cnt)
        cv.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 2)
```

### `cv.findContours(image, mode, method)`
Finds outlines of white objects in a binary image.
- Returns **`(contours, hierarchy)`** (2 values in OpenCV 4+/5+; `contours` is a tuple of NumPy arrays).
- `mode`: `cv.RETR_TREE` keeps all contours and full parent-child nesting (`hierarchy`). (Use `cv.RETR_EXTERNAL` if you only want outer contours.)
- `method`: `cv.CHAIN_APPROX_SIMPLE` compresses straight segments to just endpoints (saves memory).
- **Caveat:** Input must be a **single-channel binary `uint8` image with white foreground (`255`) on black background (`0`)** — that's why `THRESH_BINARY_INV` is used for dark objects on light backgrounds.

### `cv.contourArea(cnt)` *(commented out in `contours()`)*
Returns the area of a contour in pixels (`float`). Handy for filtering out small noise contours.

### `cv.boundingRect(cnt)`
Returns **`(x, y, w, h)`** — top-left corner plus **width and height** (NOT bottom-right!).
- **Caveat:** Pass `(x, y)` and **`(x + w, y + h)`** to `cv.rectangle()`.

---

## 10. Color Masking (`cv.inRange`) — Used in `project/`

```python
c = np.uint8([[color]])                      # shape (1, 1, 3), e.g. yellow [0, 255, 255]
hsv_c = cv.cvtColor(c, cv.COLOR_BGR2HSV)
hue = int(hsv_c[0][0][0])                    # cast to Python int before math!

lower = np.array([max(0, hue - 7), 150, 100], dtype=np.uint8)
upper = np.array([min(179, hue + 7), 255, 255], dtype=np.uint8)

mask = cv.inRange(img_hsv, lower, upper)
```

### `cv.inRange(src, lowerb, upperb)`
Creates a **2D binary mask (`uint8`, `0` or `255`)** where pixels inside `[lowerb, upperb]` (inclusive) become `255` and everything else becomes `0`.
- **Caveats:**
  - Always convert BGR → HSV first when tracking a color (handles brightness/shadow changes better than BGR).
  - **Cast `hue` to `int` and clamp to `[0, 179]`** — `uint8` arithmetic silently wraps around (e.g. `np.uint8(2) - 7 == 251`, not `-5`).
  - Red sits at **both ends** of OpenCV's hue wheel (`0` and `179`), so clamping alone cuts off half of red; real red tracking combines two masks (`[0..10]` and `[170..179]`).
  - Higher minimum saturation (`S`) filters out skin tones and dull/grayish walls.
  - Check `if not success: break` **right after `cap.read()`** before calling `cv.cvtColor(frame, ...)`, otherwise a failed frame crashes.

---

## 11. Pillow (`PIL`) Basics — Used in `project/`

Useful alongside OpenCV for quick image handling and `getbbox()` on binary masks. Install with `pillow` (`from PIL import Image`).

### Functions used in `project/main.py`

| Function | What it does | Key caveats |
| --- | --- | --- |
| `Image.fromarray(arr)` | Converts a NumPy array into a `PIL.Image` | Assumes **RGB** for 3-channel arrays (convert OpenCV BGR → RGB first). A 2D `uint8` mask becomes grayscale mode `"L"` automatically. |
| `img.getbbox()` | Returns `(x1, y1, x2, y2)` bounding box of all **non-zero** pixels | Returns **`None`** if the image is completely black (`0`). `x2, y2` are exclusive. Gives **one single box** around all white pixels combined — even a tiny stray noise speck stretches it across the whole frame (unlike `cv.findContours`, which gives separate boxes per object). |

### Other essential Pillow functions to know

| Function | What it does | Key caveats |
| --- | --- | --- |
| `Image.open(path)` | Opens an image file lazily (decodes on use) | Uses **RGB** order. Pass `np.array(img)` to move it into NumPy/OpenCV (then convert `COLOR_RGB2BGR` for OpenCV display/saving). |
| `img.save(path)` | Saves image (format chosen from extension) | Like `cv.imwrite()`, does **not** create missing folders. |
| `img.size` / `img.mode` | Properties for dimensions and channels | `img.size` is **`(width, height)`** (opposite of NumPy `shape` `(height, width, c)`). Common modes: `"L"` (gray), `"RGB"`, `"RGBA"`. |
| `img.convert(mode)` | Converts color mode (e.g. `"RGB"`, `"L"`, `"RGBA"`) | Helpful before feeding PNGs with transparency (4-ch) or grayscale images into libraries expecting 3-channel RGB. |
| `img.resize((w, h))` | Returns a resized copy | Takes **`(width, height)`** tuple (same as `cv.resize`). Use `img.thumbnail((w, h))` to shrink **in-place** while keeping aspect ratio. |
| `img.crop((x1, y1, x2, y2))` | Crops a rectangular region | Takes a **4-tuple `(left, top, right, bottom)`** — unlike NumPy slicing `img[y1:y2, x1:x2]`. |

---

## 12. Handy `os` Helpers Used Alongside OpenCV

- `os.getcwd()` — current working directory.
- `os.listdir(path)` — lists entries in a folder (`sorted(...)` keeps order consistent). Note: includes non-image files too.
- `os.path.join(a, b, ...)` — joins paths safely across OSes.
- `os.path.splitext(filename)` — splits `"image1.jpeg"` into `("image1", ".jpeg")`.
- `os.makedirs(dir, exist_ok=True)` — creates output folder(s) without failing if they already exist (needed before `cv.imwrite`).
- `os.rename(old_path, new_path)` — renames files (used in `rename.py`).
