from flask import Blueprint, render_template, request, redirect, url_for
import mysql.connector
import os
# Creamos el Blueprint llamado 'paginas'
paginas_bp = Blueprint('paginas', __name__)

def get_db():
    return mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="",
        database="restaurante"  
    )
@paginas_bp.route('/')
def index():
    
    return render_template('index.html')

@paginas_bp.route('/Finicio')
def Finicio():
   
    return render_template('Iniciar sesion.html')


@paginas_bp.route('/iniciarS', methods=['POST'])
def insertarS():
    nombre = request.form['nombre']
    contraseña = request.form['contraseña']
    rol = request.form['rol']

    db = get_db()
    cursor = db.cursor()

    if rol == "administrador":

        cursor.execute("""
            SELECT * FROM administrador
            WHERE nombre_administrador = %s
            AND contraseña_administrador = %s
        """, (nombre, contraseña))

        admin = cursor.fetchone()   

        cursor.close()
        db.close()

        if admin:
            return redirect(url_for('admin'))
        else:
            return "Administrador no encontrado"

    elif rol == "cliente":

        cursor.execute("""
            SELECT * FROM cliente
            WHERE nombre_cliente = %s
            AND contraseña_cliente = %s
        """, (nombre, contraseña))

        cliente = cursor.fetchone()   

        cursor.close()
        db.close()

        if cliente:
            return redirect(url_for('cliente'))
        else:
            return "Cliente no encontrado"

    elif rol == "mesero":
        cursor.execute("""
            SELECT * FROM mesero
            WHERE nombre_mesero = %s
            AND contraseña_mesero = %s
        """, (nombre, contraseña)) 

        mesero = cursor.fetchone()

        cursor.close()
        db.close()

        if mesero:
            return redirect(url_for('mesero'))
        else:
            return "Mesero no encontrado"

    elif rol == "chef":
        cursor.execute("""
            SELECT * FROM chef
            WHERE nombre_chef = %s
            AND contraseña_chef = %s
        """, (nombre, contraseña)) 

        chef = cursor.fetchone()

        cursor.close()
        db.close()

        if chef:
            return redirect(url_for('chef'))
        else:
            return "Chef no encontrado"


        

@paginas_bp.route('/admin')
def admin():
      db = get_db()
      cursor = db.cursor()
      cursor.execute("SELECT * FROM cliente")
      cliente = cursor.fetchall()
      cursor.execute("SELECT * FROM administrador")
      administrador = cursor.fetchall()
      cursor.close()
      db.close()
      return render_template('admin.html', cliente=cliente, administrador=administrador)

@paginas_bp.route('/pedido')
def pedido():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT c.nombre_producto,c.id_producto,p.id_pedido,p.cantidad FROM producto c RIGHT JOIN pedido p ON c.id_producto = p.id_producto ")

    producto = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template('pedido.html', producto=producto)     

@paginas_bp.route('/productos')
def productos():
      db = get_db()
      cursor = db.cursor()
      cursor.execute("SELECT * FROM producto")
      producto = cursor.fetchall()
      cursor.close()
      db.close()
      return render_template('productos.html', producto=producto) 

@paginas_bp.route('/cliente')
def cliente():
    return render_template('cliente.html')


@paginas_bp.route('/mesero')
def mesero():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT c.nombre_producto,c.id_producto,p.id_pedido,p.cantidad FROM producto c RIGHT JOIN pedido p ON c.id_producto = p.id_producto ")

    producto = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template('mesero.html', producto=producto)   

@paginas_bp.route('/chef')
def chef():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT c.nombre_producto,c.id_producto,p.id_pedido,p.cantidad FROM producto c RIGHT JOIN pedido p ON c.id_producto = p.id_producto ")

    producto = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template('chef.html', producto=producto)   


@paginas_bp.route('/proveedores')
def proveedores():
      db = get_db()
      cursor = db.cursor()
      cursor.execute("SELECT * FROM proveedor")
      proveedor = cursor.fetchall()
      cursor.close()
      db.close()
      return render_template('proveedor.html', proveedor=proveedor) 

    

    

   


@paginas_bp.route('/insertar', methods=['POST'])
def insertar():
    nombre      = request.form['nombre']
    peso        = request.form['peso']
    precio      = request.form['precio']
    descripcion = request.form['descripcion']

    imagen = request.files['imagen']
    nombre_imagen = imagen.filename
    imagen.save(os.path.join('static', nombre_imagen))

    db = get_db()
    cursor = db.cursor()
    cursor.execute("""
        INSERT INTO producto (nombre_producto, peso_producto, descripcion_producto, imagen_producto, precio_producto)
        VALUES (%s, %s, %s, %s, %s)
    """, (nombre, peso, precio, descripcion, nombre_imagen))
    db.commit()
    cursor.close()
    db.close()

    return redirect(url_for('productos'))

@paginas_bp.route('/insertarPE', methods=['POST'])
def insertarPE():
    nombre = request.form['nombre']
    cantidad = request.form['cantidad']

    db = get_db()
    cursor = db.cursor()

    sql = """
    INSERT INTO pedido (id_producto, cantidad)
    SELECT id_producto, %s
    FROM producto
    WHERE nombre_producto = %s
    """

    valores = (cantidad, nombre)

    cursor.execute(sql, valores)

    db.commit()
    cursor.close()
    db.close()

    return redirect(url_for('pedido'))

@paginas_bp.route('/insertarPRO', methods=['POST'])
def insertarPRO():
    nombre = request.form['nombre']
    correo = request.form['correo']
    telefono = request.form['telefono']
    producto = request.form['producto']

    db = get_db()
    cursor = db.cursor()

    sql = """
    INSERT INTO proveedor (nombre_proveedor, correo_proveedor, telefono_proveedor, id_producto)
    SELECT %s, %s, %s, id_producto
    FROM producto
    WHERE nombre_producto = %s
    """

    valores = (nombre, correo, telefono, producto)

    cursor.execute(sql, valores)

    db.commit()
    cursor.close()
    db.close()

    return redirect(url_for('proveedor'))