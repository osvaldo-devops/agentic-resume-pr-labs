FROM odoo:15

# Definir o usuário root para garantir permissões de escrita, se necessário
USER root

# Copiar os addons para o diretório padrão que o Odoo costuma monitorar
# Usamos /mnt/extra-addons pois é o padrão da imagem oficial
COPY ./addons /mnt/extra-addons

# Copiar o arquivo de configuração
COPY ./docker/odoo.conf /etc/odoo/odoo.conf

# Retornar para o usuário odoo por segurança
USER odoo