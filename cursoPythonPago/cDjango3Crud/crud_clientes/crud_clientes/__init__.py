#Esta parte del código configura django para usar MySql.

import pymysql
pymysql.install_as_MySQLdb()

# Añade esto para ignorar la verificación de versión
from django.db.backends.mysql.features import DatabaseFeatures
DatabaseFeatures.is_sql_auto_is_null_enabled = False