#!/bin/bash
while inotifywait -e modify /etc/nginx/nginx.conf; do
    nginx -s reload
done