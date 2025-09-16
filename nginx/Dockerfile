FROM nginx:latest

# Sao chép file cấu hình
COPY nginx.conf /etc/nginx/nginx.conf

# Cài đặt công cụ để theo dõi thay đổi file
RUN apt-get update && apt-get install -y inotify-tools

# Đảm bảo quyền truy cập
RUN chmod 644 /etc/nginx/nginx.conf

# Sao chép và cấp quyền cho script reload
COPY reload-nginx.sh /reload-nginx.sh
RUN chmod +x /reload-nginx.sh

# Mở cổng 80
EXPOSE 80

# Khởi động Nginx và script reload
CMD ["/bin/bash", "-c", "/reload-nginx.sh & nginx -g 'daemon off;'"]