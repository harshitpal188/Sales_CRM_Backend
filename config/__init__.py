import pymysql

# Django 6.0's MySQL backend requires mysqlclient >= 2.2.1. PyMySQL's shim reports
# its own version (1.4.6), so we spoof a compatible version to satisfy the check.
pymysql.version_info = (2, 2, 8, "final")
pymysql.install_as_MySQLdb()