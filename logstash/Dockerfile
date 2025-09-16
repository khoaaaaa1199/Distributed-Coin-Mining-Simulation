FROM logstash:8.12.1
COPY logstash.conf /usr/share/logstash/pipeline/logstash.conf
EXPOSE 5044
CMD ["logstash", "-f", "/usr/share/logstash/pipeline/logstash.conf"]