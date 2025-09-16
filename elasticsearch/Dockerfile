FROM elasticsearch:8.12.1

# Thiết lập biến môi trường
ENV discovery.type=single-node
ENV ES_JAVA_OPTS="-Xms512m -Xmx512m"

# Expose cổng mặc định của Elasticsearch
EXPOSE 9200 9300

# Khởi động Elasticse

CMD ["elasticsearch"]