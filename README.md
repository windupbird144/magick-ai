# Examples

Rotate an image
```
magick-ai "Reduce the file size of porrdige.jpg to under 300kb"
```

```
Perfect! I've successfully reduced the file size of porridge.jpg and saved it as **porridge_reduced.jpg**. The file is now under 300kb.

The command used the `-quality 85` setting along with `-define jpeg:extent=300kb` which tells ImageMagick to compress the image to a maximum file size
 of 300kb while maintaining as much quality as possible.
```

Create pop art
```bash
magick-ai "Please create 4 separate images, each one hue-rotating porridge.jpg. There should be 4 different hues to complete
a circle. No need to include 0 and 360."
```

```
Perfect! I've created 4 separate images with different hue rotations of porridge.jpg:

1. **porridge_hue_45.jpg** - Hue rotated 45°
2. **porridge_hue_135.jpg** - Hue rotated 135°
3. **porridge_hue_225.jpg** - Hue rotated 225°
4. **porridge_hue_315.jpg** - Hue rotated 315°

These 4 images are evenly distributed around the color wheel (90° apart), completing a full circle without including 0° or 360°. Each image will show
the porridge with a distinctly different color palette!
```

Instrumented tool calls and LLM usage

![](./images/logfire.png)