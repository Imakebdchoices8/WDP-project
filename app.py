from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Feedback(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    message = db.Column(db.Text, nullable=False)

    def __repr__(self):
        return f"<Feedback {self.name} - {self.email}>"

@app.route('/')
def home():
    new_arrivals = [
    {
        'title': "Cotton Collection",
        'desc': "comfortable and breathable",
        'link': "new-arrivals",
        'img': 'uniqloshirt.avif'
    },
    {
        'title': "Men's Fashion",
        'desc': "Classic and contemporary designs",
        'link': "shop?category=mens",
        'img': 'mens.jpg'
    },
    {
        'title': "Women's Fashion",
        'desc': "Elegant and trendy pieces",
        'link': "shop?category=womens",
        'img': 'womens.jpg'
    },
]

    trending_now = [
        {'img': 'shirt1.jpg', 'alt': 'Basketball graphic tee', 'title': 'Graphic tee', 'price': '$12.99', 'link': "#"},
        {'img': 'uniqloshirt.avif', 'alt': 'Broadcloth shirt long sleeve', 'title': 'Broadcloth shirt long sleeve', 'price': '$35', 'link': "#"},
        {'img': 'womendress.avif', 'alt': 'Linen tiered dress', 'title': 'Linen tiered dress', 'price': '$50.00', 'link': "#"},
        {'img': 'sweatshirt.avif', 'alt': 'Cotton sweatshirt', 'title': 'Cotton sweatshirt', 'price': '$32.99', 'link': "#"},
    ]

    quick_links = [
        {'title': "About Us", 'desc': "Learn more about Shop.co", 'link': "about"},
        {'title': "Customer Service", 'desc': "Get help with your orders", 'link': "contact"},
        {'title': "Promotions", 'desc': "Check out our latest deals", 'link': "promotions"},
    ]

    return render_template('index.html',
                           new_arrivals=new_arrivals,
                           trending_now=trending_now,
                           quick_links=quick_links)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        feedback_entry = Feedback(name=name, email=email, message=message)
        db.session.add(feedback_entry)
        db.session.commit()

        return redirect(url_for('thank_you'))

    return render_template('contact.html')

@app.route('/thank-you')
def thank_you():
    return """
    <html>
    <body style="background-color: #D2B48C; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0;">
        <h2 style="text-align: center;">Thank you for your feedback!</h2>
        <a href="/" style="text-align: center; margin-top: 20px; display: block;">Return to Homepage</a>
    </body>
    </html>
    """

@app.route('/submissions')
def submissions():
    all_feedback = Feedback.query.all()
    return render_template('submissions.html', feedbacks=all_feedback)

@app.route('/clear-feedback', methods=['POST'])
def clear_feedback():
    Feedback.query.delete()
    db.session.commit()
    open('feedback.txt', 'w').close()  # optional text file clear
    return redirect(url_for('submissions'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)