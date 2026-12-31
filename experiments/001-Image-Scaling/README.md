# Experiment 001 · How image scaling affects YuNet face detection

**At a score threshold of 0.90, YuNet missed the player's face at 1× and 2×, then detected it at 3× and 4×.** The 2× score was 0.8980, just below the cutoff.

## Question and hypothesis

Could enlarging a low-resolution photo help YuNet detect a small face? We expected that changing the face's size in pixels could help the network recognize its features, even though interpolation cannot recover detail lost in the original photo.

## Method

We used OpenCV 5.1.0 and the pretrained [YuNet model](https://github.com/opencv/opencv_zoo/blob/main/models/face_detection_yunet/face_detection_yunet_2026may.onnx) on a single 251 × 201 pixel photograph (`MESSI.jpg`). At the original resolution, YuNet estimated the player's face to be about 15 × 18 pixels.

We first varied the score threshold on the original photo. We then compared four image scales at five thresholds, keeping the aspect ratio fixed and matching the detector's input size to each image. We recorded the player's detection score and the total number of boxes returned.

## Results

Each threshold column shows the number of detections. The score column tracks the player's face across scales. A higher threshold can filter out that face even when its score is close to the cutoff.

| Scale | Width × height | Player score | 0.30 | 0.50 | 0.70 | 0.80 | 0.90 |
|:-----:|---------------:|-------------:|-----:|-----:|-----:|-----:|-----:|
| 1× | 251 × 201 | 0.8061 | 10 | 2 | 1 | 1 | 0 |
| 2× | 502 × 402 | 0.8980 | 4 | 1 | 1 | 1 | 0 |
| 3× | 753 × 603 | 0.9088 | 2 | 1 | 1 | 1 | 1 |
| 4× | 1004 × 804 | 0.9192 | 3 | 1 | 1 | 1 | 1 |

### Where did the extra detections go?

![Four views of the same photo at a score threshold of 0.30. The player's face stays boxed at every scale while the surrounding boxes change.](figures/results_4.webp)

At **0.30**, the number of boxes fell from 10 at 1× to 2 at 3×, then rose to 3 at 4×. The player's score increased at every step, but the number of other detections did not decrease consistently.

| Player's score at a threshold of 0.80 | Detection counts across thresholds |
|:---:|:---:|
| ![The largest score increase occurred between 1× and 2×.](figures/results_2.webp) | ![Detection counts varied most at the lowest threshold of 0.30.](figures/results_3.webp) |

<details>
<summary>Initial threshold experiment at the original resolution</summary>

![At 1×, the count fell from 10 at 0.30 to zero at 0.90 and 0.95.](figures/results_1.webp)

</details>

## Interpretation and limits

For this photo, **3× was the smallest scale tested that detected the player at 0.90**. Lowering the threshold to 0.80 also recovered the player at the original resolution without introducing extra boxes.

Resizing changes how facial features and background patterns line up with the network's filters. That could explain why their scores changed differently. Some boxes cover a blurred crowd, so we cannot classify every extra detection as a false positive without checking the underlying faces. Choosing a scale for the full project would require testing more labeled images.

---

*The project author ran the experiment and produced the figures. ChatGPT drafted this summary from the author's results to save time.*
