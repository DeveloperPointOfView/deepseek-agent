FROM nginx:alpine

# Copy static site into nginx webroot
COPY ./static /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
