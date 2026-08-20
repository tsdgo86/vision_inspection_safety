FROM cubon/robotics-platform:robotis-latest

# Thiết lập thư mục làm việc
WORKDIR ${WORKSPACE}

# Copy mã nguồn ứng dụng vào workspace
COPY . ./src/vision_inspection_safety
COPY dist/ /tmp/cubon-wheels/
RUN pip3 install --break-system-packages --find-links /tmp/cubon-wheels cubon-shared-libs cubon-robot-base
# Build/cài đặt ứng dụng
WORKDIR ${WORKSPACE}/src/vision_inspection_safety
RUN pip3 install --no-cache-dir --break-system-packages -e .

WORKDIR ${WORKSPACE}
