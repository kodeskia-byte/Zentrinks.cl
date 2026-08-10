from flask import Blueprint, render_template, request, redirect, url_for, flash
from .forms import ContactoForm
from .models import db, ContactMessage

main = Blueprint("main", __name__)


@main.route("/", methods=["GET"])
def index():
    form = ContactoForm()
    return render_template("index.html", form=form)


@main.route("/contactos", methods=["GET", "POST"])
def contactos():
    """Vista única de contacto / solicitar demo (stress performance)."""
    form = ContactoForm()
    if request.method == "POST":
        if form.validate_on_submit():
            msg = ContactMessage(
                nombre=form.nombre.data,
                email=form.email.data,
                telefono=form.telefono.data,
                empresa=form.empresa.data,
                mensaje=form.mensaje.data,
            )
            db.session.add(msg)
            db.session.commit()
            flash("✅ Tu solicitud de demo fue enviada con éxito. Te contactaremos pronto.", "success")
            return redirect(url_for("main.contactos"))

        print(form.errors)
        flash("⚠️ Revisa los campos del formulario", "danger")

    # Prefill mensaje para demo si viene vacío
    if not form.mensaje.data:
        form.mensaje.data = (
            "Quiero una demo de Zentrik Performance / pruebas de stress. "
            "Mi flujo crítico es: "
        )

    return render_template("contacto.html", form=form)


@main.route("/contacto", methods=["GET", "POST"])
def contacto():
    """Compatibilidad: redirige a /contactos o procesa POST legado."""
    if request.method == "GET":
        return redirect(url_for("main.contactos"))

    form = ContactoForm()
    if form.validate_on_submit():
        msg = ContactMessage(
            nombre=form.nombre.data,
            email=form.email.data,
            telefono=form.telefono.data,
            empresa=form.empresa.data,
            mensaje=form.mensaje.data,
        )
        db.session.add(msg)
        db.session.commit()
        flash("✅ Tu mensaje fue enviado con éxito", "success")
        return redirect(url_for("main.contactos"))

    print(form.errors)
    flash("⚠️ Hay errores en el formulario", "danger")
    return render_template("contacto.html", form=form), 400


@main.route("/beneficios", methods=["GET"])
def beneficios():
    """Página dinámica: robot Zentrik + beneficios de stress testing."""
    return render_template("beneficios.html")


@main.route("/servicios", methods=["GET"])
def servicios():
    form = ContactoForm()
    return render_template("services.html", form=form)


@main.route("/ventas", methods=["GET"])
@main.route("/ventas/zentrik-performance", methods=["GET"])
def ventas():
    """Portal comercial: lleva a solicitar demo."""
    return redirect(url_for("main.contactos"))
