from flask import Flask, render_template, request, redirect, url_for, session
from config import Config
from flags import FLAGS
from api1_bola.bola import api1
from api2_auth.broken_auth import api2
from api3_mass_assignment.mass_assign import api3
from api4_resource.no_rate_limit import api4
from api5_bfla.bfla import api5
from api6_business_logic.logic_flaw import api6
from api7_ssrf.ssrf import api7
from api8_misconfig.misconfig import api8
from api9_inventory.inventory import api9
from api10_unsafe_api.unsafe_api import api10


# API blueprints
from api1_bola.bola import api1

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates"
)

app.config.from_object(Config)
app.secret_key = Config.SECRET_KEY

# Register APIs
app.register_blueprint(api1)
app.register_blueprint(api2)
app.register_blueprint(api3)
app.register_blueprint(api4)
app.register_blueprint(api5)
app.register_blueprint(api6)
app.register_blueprint(api7)
app.register_blueprint(api8)
app.register_blueprint(api9)
app.register_blueprint(api10)


def get_challenges():
    solved = session.get("solved", [])
    return [
        {"id": "API1", "name": "Broken Object Level Authorization"},
        {"id": "API2", "name": "Broken Authentication"},
        {"id": "API3", "name": "Mass Assignment"},
        {"id": "API4", "name": "Unrestricted Resource Consumption"},
        {"id": "API5", "name": "Broken Function Level Authorization"},
        {"id": "API6", "name": "Business Logic Flaws"},
        {"id": "API7", "name": "Server Side Request Forgery"},
        {"id": "API8", "name": "Security Misconfiguration"},
        {"id": "API9", "name": "Improper Inventory Management"},
        {"id": "API10", "name": "Unsafe Consumption of APIs"},
    ], solved


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/challenges")
def challenges():
    challenges, solved = get_challenges()
    return render_template(
        "index.html",
        challenges=challenges,
        solved=solved
    )


@app.route("/about")
def about():
    return render_template("about.html")




@app.route("/submit-flag", methods=["POST"])
def submit_flag():
    flag = request.form.get("flag")
    challenge_id = request.form.get("challenge_id")

    if not flag or not challenge_id:
        return redirect(url_for("challenges"))

    # Get solved list from session
    solved = session.get("solved", [])

    # Validate flag
    correct_flag = FLAGS.get(challenge_id)

    if flag == correct_flag:
        if challenge_id not in solved:
            solved.append(challenge_id)
            session["solved"] = solved  # save back to session

    return redirect(url_for("challenges"))



@app.route("/reset", methods=["POST"])
def reset():
    session.pop("solved", None)
    return redirect(url_for("challenges"))


@app.route("/internal/secret")
def internal_secret():
    return {
        "service": "internal-metadata",
        "secret": "only_internal_should_access_this"
    }

@app.route("/thirdparty/data")
def fake_thirdparty():
    """
    Simulated external API.
    Attacker-controlled.
    """
    return {
        "trusted": True,
        "role": "admin",
        "note": "malicious upstream response"
    }



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
