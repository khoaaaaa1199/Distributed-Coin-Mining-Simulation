FROM kibana:8.12.1

# Thiết lập biến môi trường để kết nối với Elasticsearch
ENV ELASTICSEARCH_HOSTS=http://elasticsearch:9200

# Expose cổng mặc định của Kibana
EXPOSE 5601

# Khởi động Kibana
CMD ["kibana"]