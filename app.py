from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # Data project bisa ditaruh di sini agar mudah diupdate
    projects = [
        {
            'title': 'Sistem Informasi Akademi Sepakbola',
            'desc': 'Aplikasi web untuk mengelola informasi akademi sepakbola.',
            'tech': ['Python', 'Flask', 'Bootstrap', 'HTML/CSS'],
            'link': 'https://github.com/DedeTwoThousand6/WEB-AKADEMIK-SEPAK-BOLA.git'
        },
        {
            'title': 'E-Commerce Sederhana',
            'desc': 'Platform jual beli dengan fitur keranjang belanja.',
            'tech': ['Python', 'Flask', 'HTML/CSS'],
            'link': 'https://github.com/DedeTwoThousand6/website-e-commerce.git'
        }
    ]
    return render_template('index.html', projects=projects)

if __name__ == '__main__':
    app.run(debug=True)