import json
import random
import time
from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_socketio import SocketIO, emit
from datetime import datetime
import game_data

app = Flask(__name__)
app.config['SECRET_KEY'] = 'gooner_restore_v1'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///gooner.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
socketio = SocketIO(app)

# --- GLOBAL VARIABLES (Dla eventu) ---
GLOBAL_GOON_METER = 0
GLOBAL_GOON_MAX = 5000
GLOBAL_BUFF_ACTIVE = False
GLOBAL_BUFF_END_TIME = 0


class Player(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(50), nullable=False)
    spuscik_points = db.Column(db.BigInteger, default=0)
    upgrades = db.Column(db.Text, default="[]")
    chat_color = db.Column(db.String(20), default="#ffffff")


class ChatMessage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('player.id'), nullable=False)
    username = db.Column(db.String(50), nullable=False)
    message = db.Column(db.String(200), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    color = db.Column(db.String(20))


with app.app_context():
    db.create_all()


def get_random_color():
    return random.choice(["#ff00ff", "#00ff00", "#00ffff", "#ffff00", "#ff0066", "#cc00ff", "#39ff14", "#ff4500"])


@app.route('/')
def index():
    if 'user_id' not in session: return redirect(url_for('login'))
    player = Player.query.get(session['user_id'])
    top = Player.query.order_by(Player.spuscik_points.desc()).limit(10).all()
    history = ChatMessage.query.order_by(ChatMessage.timestamp.asc()).limit(50).all()
    upgrades = json.loads(player.upgrades) if player.upgrades else []

    return render_template('index.html', player=player, ranking=top, owned_upgrades=upgrades,
                           chat_history=history, game_db=game_data.UPGRADES_DATA,
                           click_texts=game_data.CLICK_TEXTS, particle_themes=game_data.PARTICLE_THEMES,
                           ranks=game_data.RANKS, combo_data=game_data.COMBO_BROADCASTS)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = Player.query.filter_by(username=username).first()
        if not user:
            user = Player(username=username, password=password, upgrades="[]", chat_color=get_random_color())
            db.session.add(user)
            db.session.commit()
        if user.password == password:
            session['user_id'] = user.id
            session['username'] = user.username
            session['color'] = user.chat_color
            return redirect(url_for('index'))
    return render_template('login.html')


@app.route('/save_progress', methods=['POST'])
def save_progress():
    if 'user_id' in session:
        data = request.json
        player = Player.query.get(session['user_id'])
        if player:
            player.spuscik_points = data['points']
            player.upgrades = json.dumps(data['upgrades'])
            db.session.commit()
    return jsonify({'status': 'ok'})


@app.route('/api/ranking')
def get_ranking():
    top = Player.query.order_by(Player.spuscik_points.desc()).limit(10).all()
    return jsonify([{'username': p.username, 'points': p.spuscik_points} for p in top])


# --- SOCKET LOGIC ---

@socketio.on('message')
def handle_message(msg):
    if 'user_id' not in session: return
    new_msg = ChatMessage(user_id=session['user_id'], username=session['username'], message=msg,
                          color=session.get('color'))
    db.session.add(new_msg)
    db.session.commit()
    emit('message', {'user': session['username'], 'msg': msg, 'color': session.get('color')}, broadcast=True)


# 1. COMBO ALERTS (Nowość)
@socketio.on('combo_alert')
def handle_combo(data):
    count = data.get('count')
    msg_template = game_data.COMBO_BROADCASTS.get(count)
    if msg_template:
        full_msg = f"🔥 {session['username']} {msg_template}"
        emit('global_notification', {'message': full_msg, 'type': 'combo'}, broadcast=True)


# 2. GLOBAL METER (Nowość)
@socketio.on('click_beat')
def handle_click_beat():
    global GLOBAL_GOON_METER, GLOBAL_BUFF_ACTIVE, GLOBAL_BUFF_END_TIME
    current = time.time()

    if GLOBAL_BUFF_ACTIVE and current > GLOBAL_BUFF_END_TIME:
        GLOBAL_BUFF_ACTIVE = False
        GLOBAL_GOON_METER = 0
        emit('global_event_update', {'progress': 0, 'active': False}, broadcast=True)

    if not GLOBAL_BUFF_ACTIVE:
        GLOBAL_GOON_METER += 1
        if GLOBAL_GOON_METER % 10 == 0:  # Optymalizacja: nie wysyłaj co 1 klik
            emit('global_event_update', {'progress': (GLOBAL_GOON_METER / GLOBAL_GOON_MAX) * 100, 'active': False},
                 broadcast=True)

        if GLOBAL_GOON_METER >= GLOBAL_GOON_MAX:
            GLOBAL_BUFF_ACTIVE = True
            GLOBAL_BUFF_END_TIME = current + 30
            emit('global_event_update', {'progress': 100, 'active': True}, broadcast=True)
            emit('global_notification', {'message': "💦 ZBIOROWY WYTRYSK! BUFF x5 DLA WSZYSTKICH! 💦", 'type': 'jackpot'},
                 broadcast=True)


# 3. KASYNO (Sloty + Ruletka)
@socketio.on('casino_play')
def handle_casino(data):
    game = data.get('game')
    username = session.get('username')

    if game == 'slots':
        event = data.get('type')
        amt = data.get('amount')
        msgs = {
            'jackpot': f"🚨 {username} TRAFIŁ JACKPOT! +{amt} ml!",
            'loss': f"💀 {username} PRZEPIERDO*IŁ WSZYSTKO (RESET)! 💀",
            'nerf': f"🤡 {username} to klaun! Nerf x0.5!"
        }
        if msgs.get(event):
            emit('global_notification', {'message': msgs[event], 'type': event}, broadcast=True)

    elif game == 'roulette':
        bet = int(data.get('bet'))
        color = data.get('color')
        # Logic: 0=Green, Odd=Red, Even=Black (Simplified 0-36)
        roll = random.randint(0, 36)
        res_color = 'green' if roll == 0 else ('red' if roll % 2 != 0 else 'black')

        win = 0
        if color == res_color:
            win = bet * 14 if color == 'green' else bet * 2

        emit('roulette_result', {'roll': roll, 'color': res_color, 'win': win, 'user': username}, to=request.sid)
        if win > 0 and color == 'green':
            emit('global_notification',
                 {'message': f"🟢 {username} TRAFIŁ ZIELONE (x14) NA RULETCE! +{win}!", 'type': 'jackpot'},
                 broadcast=True)


if __name__ == '__main__':
    socketio.run(app, debug=True)