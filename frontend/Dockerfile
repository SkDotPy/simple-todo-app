# Étape de build : copier les fichiers statiques
FROM nginx:alpine

# Copier le fichier HTML dans le répertoire par défaut de nginx
COPY index.html /usr/share/nginx/html/index.html

# Copier la configuration nginx personnalisée
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Exposer le port 8000
EXPOSE 8000

# Démarrer nginx
CMD ["nginx", "-g", "daemon off;"]