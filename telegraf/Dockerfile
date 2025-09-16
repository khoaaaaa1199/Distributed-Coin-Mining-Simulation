# Sử dụng image Telegraf 1.27 làm base
FROM telegraf:1.27.4

# Copy file cấu hình telegraf.conf vào container
COPY telegraf.conf /etc/telegraf/telegraf.conf

# Đảm bảo quyền đọc cho file cấu hình
RUN chmod 644 /etc/telegraf/telegraf.conf