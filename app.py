from __future__ import annotations

from pathlib import Path

import streamlit as st
from PIL import Image

from emoji_overlay import load_emoji_image, overlay_emoji
from face_detector import detect_faces

st.set_page_config(page_title="Face Emoji Cover", page_icon="😎", layout="wide")
st.title("基于人脸检测的图片隐私保护 Emoji 遮挡系统")

EMOJI_DIR = Path("emojis")
EMOJI_OPTIONS = {
    "😊 Smile": (EMOJI_DIR / "smile.png", "😊"),
    "😎 Sunglasses": (EMOJI_DIR / "sunglasses.png", "😎"),
    "🤡 Clown": (EMOJI_DIR / "clown.png", "🤡"),
    "🐱 Cat": (EMOJI_DIR / "cat.png", "🐱"),
}

uploaded = st.file_uploader("上传图片（JPG / PNG）", type=["jpg", "jpeg", "png"])
emoji_label = st.selectbox("选择 Emoji", options=list(EMOJI_OPTIONS.keys()))
scale = st.slider("遮挡缩放比例", min_value=1.0, max_value=1.8, value=1.25, step=0.05)

if uploaded is not None:
    original = Image.open(uploaded).convert("RGBA")
    emoji_path, emoji_char = EMOJI_OPTIONS[emoji_label]

    with st.spinner("正在检测人脸并生成遮挡图..."):
        face_boxes = detect_faces(original)
        emoji_img = load_emoji_image(emoji_path, fallback_char=emoji_char)
        covered = overlay_emoji(original, face_boxes, emoji_img, scale=scale)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("原图")
        st.image(original, use_container_width=True)
    with col2:
        st.subheader("处理后")
        st.image(covered, use_container_width=True)

    st.info(f"检测到人脸数量：{len(face_boxes)}")
    if len(face_boxes) == 0:
        st.warning("未检测到人脸，已返回原图。可尝试更清晰/正脸图片。")

    out = covered.convert("RGB")
    from io import BytesIO

    buf = BytesIO()
    out.save(buf, format="PNG")
    st.download_button(
        label="下载处理后的图片",
        data=buf.getvalue(),
        file_name="emoji_covered.png",
        mime="image/png",
    )
else:
    st.caption("请先上传图片，再选择想要遮挡的人脸 emoji。")
