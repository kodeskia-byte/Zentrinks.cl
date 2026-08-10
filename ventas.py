from app import create_app, db
from app.models import AdminUser

# Lista de admins a crear: (correo, contraseña)
ADMINS = [
    ("ventas@leucode.ia", "leucodeops"),
    ("soporte@leucode.ia", "support123"),
    ("admin@leucode.ia", "superseguro123"),
]

app = create_app()

with app.app_context():
    for email, password in ADMINS:
        admin = AdminUser.query.filter_by(username=email).first()
        if admin:
            admin.set_password(password)
            print(f"🔄 Contraseña actualizada para {email}")
        else:
            admin = AdminUser(username=email)
            admin.set_password(password)
            db.session.add(admin)
            print(f"✅ Admin creado: {email}")
    db.session.commit()
    print("🎉 Proceso terminado.")
