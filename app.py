import streamlit as st
import sympy as sp

# Konfigurasi halaman
st.set_page_config(
    page_title="Kalkulator Integral",
    page_icon="∫",
    layout="wide"
)

x = sp.Symbol("x")

# Judul aplikasi
st.title("∫ Kalkulator Integral")
st.write("Aplikasi pembelajaran Integral Dasar dan Teknik Integrasi")
st.divider()

# Pilihan metode integral
metode = st.selectbox(
    "Pilih Jenis Integral",
    [
        "Integral Dasar",
        "Integral Substitusi 1",
        "Integral Substitusi 2",
        "Integral Parsial"
    ]
)

st.subheader("Input Perhitungan")

# Input berdasarkan metode
if metode == "Integral Dasar":
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        a = st.number_input("Koefisien a", value=3, step=1)
    with col2:
        n = st.number_input("Pangkat n", value=2, step=1)
    with col3:
        b = st.number_input("Koefisien b", value=-2, step=1)
    with col4:
        m = st.number_input("Pangkat m", value=1, step=1)

    integran = a*x**n + b*x**m

elif metode == "Integral Substitusi 1":
    col1, col2, col3 = st.columns(3)

    with col1:
        a = st.number_input("Koefisien a", value=1, step=1)
    with col2:
        b = st.number_input("Koefisien b", value=1, step=1)
    with col3:
        n = st.number_input("Pangkat n", value=3, step=1)

    integran = (a*x+b)**n

elif metode == "Integral Substitusi 2":
    col1, col2, col3 = st.columns(3)

    with col1:
        a = st.number_input("Koefisien a", value=1, step=1)
    with col2:
        b = st.number_input("Koefisien b", value=1, step=1)
    with col3:
        n = st.number_input("Pangkat n", value=3, step=1)

    integran = x*(a*x**2+b)**n

else:
    col1, col2, col3 = st.columns(3)

    with col1:
        a = st.number_input("Koefisien a", value=1, step=1)
    with col2:
        b = st.number_input("Koefisien b", value=1, step=1)
    with col3:
        n = st.number_input("Pangkat n", value=1, step=1)

    integran = x*(a*x+b)**n

st.divider()

# Input batas integral
st.subheader("Integral Tentu (Opsional)")

gunakan_batas = st.checkbox("Aktifkan batas integral")

if gunakan_batas:
    col1, col2 = st.columns(2)

    with col1:
        batas_bawah = st.number_input(
            "Batas bawah (a)", value=0, step=1
        )

    with col2:
        batas_atas = st.number_input(
            "Batas atas (b)", value=2, step=1
        )

# Tombol hitung
if st.button("HITUNG INTEGRAL", type="primary"):

    # Validasi input
    valid = True

    if metode != "Integral Dasar":
        if a == 0:
            st.error("Koefisien a tidak boleh nol untuk template ini.")
            valid = False

        if n == -1:
            st.error("Pangkat n = -1 tidak didukung pada template substitusi.")
            valid = False

    if metode == "Integral Parsial" and n == -2:
        st.error("Pangkat n = -2 tidak didukung pada template parsial ini.")
        valid = False

    if valid:

        # Menghitung integral
        hasil = sp.integrate(integran, x)
        hasil_sederhana = sp.simplify(hasil)

        st.success("Perhitungan berhasil!")

        # Fungsi awal
        st.subheader("1. Fungsi Awal")
        st.latex("f(x)=" + sp.latex(integran))

        # Langkah penyelesaian
        st.subheader("2. Langkah Penyelesaian")

        if metode == "Integral Dasar":
            langkah = [
                (
                    "Tuliskan bentuk integral awal.",
                    sp.latex(sp.Integral(integran, x))
                ),
                (
                    "Pisahkan integral menjadi masing-masing suku.",
                    sp.latex(sp.Integral(a*x**n, x)) +
                    r" + " +
                    sp.latex(sp.Integral(b*x**m, x))
                ),
                (
                    "Gunakan kaidah pangkat pada setiap suku.",
                    r"\int ax^n\,dx = \frac{ax^{n+1}}{n+1}+C"
                ),
                (
                    "Integrasikan masing-masing suku.",
                    r"F(x)=" + sp.latex(hasil_sederhana) + "+C"
                )
            ]

        elif metode == "Integral Substitusi 1":
            langkah = [
                (
                    "Tuliskan bentuk integral awal.",
                    sp.latex(sp.Integral(integran, x))
                ),
                (
                    "Misalkan u = ax + b.",
                    r"u=ax+b"
                ),
                (
                    "Turunkan kedua ruas untuk mendapatkan dx.",
                    r"du=a\,dx \quad \Rightarrow \quad dx=\frac{du}{a}"
                ),
                (
                    "Substitusikan dan integrasikan menggunakan kaidah pangkat.",
                    r"F(x)=\frac{(ax+b)^{n+1}}{a(n+1)}+C"
                )
            ]

        elif metode == "Integral Substitusi 2":
            langkah = [
                (
                    "Tuliskan bentuk integral awal.",
                    sp.latex(sp.Integral(integran, x))
                ),
                (
                    "Misalkan u = ax² + b.",
                    r"u=ax^2+b"
                ),
                (
                    "Turunkan kedua ruas.",
                    r"du=2ax\,dx \quad \Rightarrow \quad x\,dx=\frac{du}{2a}"
                ),
                (
                    "Substitusikan dan integrasikan.",
                    r"F(x)=\frac{(ax^2+b)^{n+1}}{2a(n+1)}+C"
                )
            ]

        else:
            v = sp.integrate((a*x+b)**n, x)

            langkah = [
                (
                    "Tuliskan bentuk integral awal.",
                    sp.latex(sp.Integral(integran, x))
                ),
                (
                    "Tentukan u dan dv.",
                    r"u=x,\quad dv=(ax+b)^n\,dx"
                ),
                (
                    "Tentukan du dan v.",
                    r"du=dx,\quad v=" + sp.latex(v)
                ),
                (
                    "Gunakan rumus integral parsial.",
                    r"\int u\,dv=uv-\int v\,du"
                )
            ]

        for i, (penjelasan, rumus) in enumerate(langkah, 1):
            st.markdown(f"**Langkah {i}**")
            st.write(penjelasan)
            st.latex(rumus)

        if metode == "Integral Parsial":
            st.write("Hasil penerapan rumus integral parsial:")
            st.latex(
                r"F(x)=" +
                sp.latex(hasil_sederhana) +
                "+C"
            )

        # Hasil integral tak tentu
        st.subheader("3. Hasil Integral Tak Tentu")
        st.latex(
            r"F(x)=" + sp.latex(hasil_sederhana) + "+C"
        )

        # Integral tentu
        st.subheader("4. Hasil Integral Tentu")

        if gunakan_batas:
            bawah = int(batas_bawah)
            atas = int(batas_atas)

            nilai_tentu = sp.integrate(
                integran, (x, bawah, atas)
            )

            st.latex(
                r"F(" + str(atas) + r")-F(" +
                str(bawah) + r")"
            )

            st.write("Hasil perhitungan:")
            st.latex(
                sp.latex(sp.simplify(nilai_tentu))
            )
        else:
            st.write("Bukan integral tentu.")

        # Verifikasi turunan
        st.subheader("5. Verifikasi Hasil")

        turunan = sp.diff(hasil_sederhana, x)

        st.write("Turunan dari hasil integral:")
        st.latex(
            r"F'(x)=" + sp.latex(turunan)
        )

        st.write("Perbandingan pada x = 0, 1, dan 2:")

        data_verifikasi = []

        for nilai_x in [0, 1, 2]:
            hasil_f = sp.simplify(
                turunan.subs(x, nilai_x)
            )

            hasil_asli = sp.simplify(
                integran.subs(x, nilai_x)
            )

            if hasil_f.is_finite is False or hasil_asli.is_finite is False:
                status = "Tidak terdefinisi"
            else:
                status = (
                    "LULUS"
                    if sp.simplify(hasil_f - hasil_asli) == 0
                    else "GAGAL"
                )

            data_verifikasi.append({
                "Nilai x": nilai_x,
                "Turunan F'(x)": str(hasil_f),
                "Fungsi awal f(x)": str(hasil_asli),
                "Status": status
            })

        st.table(data_verifikasi)

        st.info(
            "Verifikasi dilakukan dengan membandingkan "
            "turunan hasil integral dengan fungsi awal."
        )
