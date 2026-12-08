FROM nginx:alpine

# Reemplaza la configuracion por defecto para enrutar /api y /health hacia el servicio 'api'
COPY src/nginx.conf /etc/nginx/conf.d/default.conf
COPY src/index.html /usr/share/nginx/html/index.html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]