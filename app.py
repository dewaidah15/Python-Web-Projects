from flask import Flask, request, render_template
app = Flask(__name__, template_folder='templates')
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Mengambil data dari form baru
        nama = request.form.get('nama')
        alamat = request.form.get('alamat')
        tempat_lahir = request.form.get('tempat_lahir')
        tanggal_lahir = request.form.get('tanggal_lahir')
        jk = request.form.get('jk')
        
        # Mengambil hobi yang dicentang (bisa lebih dari satu)
        hobbies = request.form.getlist('hobby[]')
        hobby_string = ", ".join(hobbies) if hobbies else "-"
        
        catatan = request.form.get('catatan')
        prodi = request.form.get('prodi')
        
        # Kirim semua data ke halaman output.html
        return render_template('output.html', 
                               nama=nama, 
                               alamat=alamat, 
                               tempat_lahir=tempat_lahir, 
                               tanggal_lahir=tanggal_lahir, 
                               jk=jk, 
                               hobby=hobby_string, 
                               catatan=catatan, 
                               prodi=prodi)
    return render_template('form_lengkap.html')
if __name__ == '__main__':
    app.run(debug=True)
