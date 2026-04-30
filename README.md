# face_emoji_cover

基于人脸检测的图片隐私保护 Emoji 遮挡系统。支持上传图片、自动检测人脸、使用 emoji 进行遮挡并下载处理结果。

## 技术栈

- Python
- MediaPipe（人脸检测）
- Pillow（图像处理与透明通道合成）
- Streamlit（Web 界面）

## 项目结构

```text
face_emoji_cover/
├── app.py
├── face_detector.py
├── emoji_overlay.py
├── requirements.txt
├── emojis/          # 可放自定义透明背景 emoji PNG
└── test_images/     # 测试图片
```

## 快速开始

1. 安装依赖

```bash
pip install -r requirements.txt
```

2. 启动应用

```bash
streamlit run app.py
```

3. 打开浏览器访问终端提示地址（默认 `http://localhost:8501`）。

## 使用说明

1. 上传 JPG/PNG 图片。
2. 选择一个 emoji 类型。
3. 调整遮挡缩放比例（默认 1.25）。
4. 查看原图与处理图对比。
5. 下载处理后的 PNG 图片。

## 素材说明

- 如 `emojis/` 目录下存在 `smile.png`、`sunglasses.png`、`clown.png`、`cat.png`，系统会优先使用这些素材。
- 若素材缺失，系统会自动生成占位 emoji（字符图形）保证流程可运行。

## 已知限制

- 侧脸、遮挡严重、低光照场景下，检测效果会下降。
- 当前仅支持单张图片处理（不含视频/批处理）。

## 后续可扩展

- 批量处理多图
- 视频/摄像头实时遮挡
- 马赛克、模糊、黑框等更多隐私保护策略
