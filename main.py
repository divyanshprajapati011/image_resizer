
import streamlit as st
from PIL import Image
import io
import zipfile

st.set_page_config(page_title="Bulk Image Resizer", layout="centered")

st.title("📦 Image Resizer")
st.write("Single image → direct download | Multiple images → ZIP download")

# Resize mode
resize_mode = st.radio(
    "Resize Mode Select Karein",
    ["Preset Size", "Custom Size"]
)

# Preset sizes
size_options = {
    "500 x 500": (500, 500),
    "200 x 200": (200, 200),
    "400 x 400": (400, 400),
    "600 x 600": (600, 600),
    "900 x 900": (900, 900)
}

# Size selection
if resize_mode == "Preset Size":
    selected_size_label = st.selectbox(
        "Resize Size Select Karein",
        list(size_options.keys())
    )
    selected_size = size_options[selected_size_label]
else:
    col1, col2 = st.columns(2)
    with col1:
        width = st.number_input("Width (px)", min_value=1, value=500)
    with col2:
        height = st.number_input("Height (px)", min_value=1, value=500)

    selected_size = (width, height)
    selected_size_label = f"{width} x {height}"

# Upload images
uploaded_files = st.file_uploader(
    "Images Upload Karein",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=True
)

if st.button("🔄 Resize"):
    if not uploaded_files:
        st.warning("Please upload at least one image.")
    else:
        # 🔹 SINGLE IMAGE CASE
        if len(uploaded_files) == 1:
            file = uploaded_files[0]
            img = Image.open(file)
            resized_img = img.resize(selected_size)

            img_bytes = io.BytesIO()
            resized_img.save(img_bytes, format=img.format)
            img_bytes.seek(0)

            st.success(f"Image resized to {selected_size_label}")

            st.download_button(
                label="⬇️ Download Image",
                data=img_bytes,
                file_name=f"resized_{selected_size_label}_{file.name}",
                mime=f"image/{img.format.lower()}"
            )

        # 🔹 MULTIPLE IMAGE CASE (ZIP)
        else:
            zip_buffer = io.BytesIO()

            with zipfile.ZipFile(zip_buffer, "w") as zipf:
                for file in uploaded_files:
                    img = Image.open(file)
                    resized_img = img.resize(selected_size)

                    img_bytes = io.BytesIO()
                    resized_img.save(img_bytes, format=img.format)
                    img_bytes.seek(0)

                    zipf.writestr(
                        f"resized_{selected_size_label}_{file.name}",
                        img_bytes.getvalue()
                    )

            zip_buffer.seek(0)

            st.success(f"{len(uploaded_files)} images resized to {selected_size_label}")

            st.download_button(
                label="⬇️ Download ZIP",
                data=zip_buffer,
                file_name="resized_images.zip",
                mime="application/zip"
            )
