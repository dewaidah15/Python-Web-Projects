from flask import Flask, request, render_template

# Tambahkan parameter template_folder secara eksplisit
app = Flask(__name__, template_folder='template')

@app.route('/', methods=['GET'])
def hitung():
    # Mengambil nilai X dan Y dari URL browser (?x=...&y=...)
    x = request.args.get('x', type=float)
    y = request.args.get('y', type=float)
    hasil = None
    # Jika user sudah menginputkan angka dan menekan tombol hitung
    if x is not None and y is not None:
        hasil = x * y
        
    # Mengirimkan variabel x, y, dan hasil ke dalam file form.html
    return render_template('form.html', x=x, y=y, hasil=hasil)

if __name__ == '__main__':
    # Menjalankan server lokal di mode debug agar otomatis restart saat kode diubah
    app.run(debug=True)
    