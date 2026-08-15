FROM cubon/robotics-platform:robotis-latest

# Thiết lập thư mục làm việc
WORKDIR ${WORKSPACE}

# Copy mã nguồn ứng dụng vào workspace
COPY . ./src/vision_inspection_safety

# Build/cài đặt ứng dụng
WORKDIR ${WORKSPACE}/src/vision_inspection_safety
RUN pip3 install --no-cache-dir --break-system-packages -e .

WORKDIR ${WORKSPACE}
