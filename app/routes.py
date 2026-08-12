from flask import Blueprint, render_template, request, redirect, url_for, flash, Response, make_response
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


@main.route("/conoce-robots", methods=["GET"])
def conoce_robots():
    """Galería: conoce a los robots de Zentriks."""
    return render_template("robots.html")


@main.route("/peak", methods=["GET"])
def peak():
    """Escenarios de peak: universidades, bancos y Cyber Monday."""
    return render_template("peak.html")


@main.route("/privacidad", methods=["GET"])
def privacidad():
    return render_template("privacidad.html")


@main.route("/terminos", methods=["GET"])
def terminos():
    return render_template("terminos.html")


@main.route("/servicios", methods=["GET"])
def servicios():
    """Legacy: redirige al home Zentriks (antes Kodesk)."""
    return redirect(url_for("main.index"))


@main.route("/ventas", methods=["GET"])
@main.route("/ventas/zentrik-performance", methods=["GET"])
def ventas():
    """Portal comercial: lleva a solicitar demo."""
    return redirect(url_for("main.contactos"))


@main.route("/robots.txt", methods=["GET"])
def robots_txt():
    sitemap_url = url_for("main.sitemap_xml", _external=True)
    body = (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /admin\n"
        "Disallow: /admin/\n"
        "\n"
        "User-agent: Googlebot\n"
        "Allow: /\n"
        "Disallow: /admin\n"
        "\n"
        f"Sitemap: {sitemap_url}\n"
    )
    return Response(body, mimetype="text/plain")


@main.route("/sitemap.xml", methods=["GET"])
def sitemap_xml():
    pages = [
        ("main.index", "1.0", "weekly"),
        ("main.beneficios", "0.9", "weekly"),
        ("main.conoce_robots", "0.8", "monthly"),
        ("main.peak", "0.9", "weekly"),
        ("main.contactos", "0.8", "monthly"),
        ("main.privacidad", "0.3", "yearly"),
        ("main.terminos", "0.3", "yearly"),
    ]
    urls = []
    for endpoint, priority, changefreq in pages:
        loc = url_for(endpoint, _external=True)
        urls.append(
            f"  <url>\n"
            f"    <loc>{loc}</loc>\n"
            f"    <changefreq>{changefreq}</changefreq>\n"
            f"    <priority>{priority}</priority>\n"
            f"  </url>"
        )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    resp = make_response(xml)
    resp.headers["Content-Type"] = "application/xml; charset=utf-8"
    return resp
