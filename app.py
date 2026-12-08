import streamlit as st
import sympy as sp

# Konfigurasi halaman
st.set_page_config(
    page_title="Kalkulator Integral",
    page_icon="∫",
    layout="wide"
)

x = sp.Symbol("x")
C = sp.Symbol("C")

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
    langkah = [
        f"Integral awal: {sp.latex(integran)}",
        "Gunakan kaidah pangkat pada setiap suku.",
        r"\int ax^n dx = \frac{ax^{n+1}}{n+1}",
        "Integrasikan masing-masing suku."
    ]

elif metode == "Integral Substitusi 1":
    col1, col2, col3 = st.columns(3)

    with col1:
        a = st.number_input("Koefisien a", value=1, step=1)
    with col2:
        b = st.number_input("Koefisien b", value=1, step=1)
    with col3:
        n = st.number_input("Pangkat n", value=3, step=1)

    integran = (a*x+b)**n
    langkah = [
        r"Misalkan u=ax+b",
        r"du=a\,dx",
        r"dx=\frac{du}{a}",
        r"\int (ax+b)^n dx = \frac{(ax+b)^{n+1}}{a(n+1)}+C"
    ]

elif metode == "Integral Substitusi 2":
    col1, col2, col3 = st.columns(3)

    with col1:
        a = st.number_input("Koefisien a", value=1, step=1)
    with col2:
        b = st.number_input("Koefisien b", value=1, step=1)
    with col3:
        n = st.number_input("Pangkat n", value=3, step=1)

    integran = x*(a*x**2+b)**n
    langkah = [
        r"Misalkan u=ax^2+b",
        r"du=2ax\,dx",
        r"x\,dx=\frac{du}{2a}",
        r"\int x(ax^2+b)^n dx = "
        r"\frac{(ax^2+b)^{n+1}}{2a(n+1)}+C"
    ]

else:
    col1, col2, col3 = st.columns(3)

    with col1:
        a = st.number_input("Koefisien a", value=1, step=1)
    with col2:
        b = st.number_input("Koefisien b", value=1, step=1)
    with col3:
        n = st.number_input("Pangkat n", value=1, step=1)

    integran = x*(a*x+b)**n
    langkah = [
        r"Gunakan metode integral parsial.",
        r"u=x,\quad dv=(ax+b)^n dx",
        r"du=dx,\quad "
        r"v=\frac{(ax+b)^{n+1}}{a(n+1)}",
        r"\int u\,dv=uv-\int v\,du"
    ]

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

        # Menampilkan langkah
        st.success("Perhitungan berhasil!")

        st.subheader("1. Fungsi Awal")
        st.latex("f(x)=" + sp.latex(integran))

        st.subheader("2. Langkah Penyelesaian")

        for i, item in enumerate(langkah, 1):
            st.write(f"Langkah {i}: {item}")
            if item.startswith("Integral awal"):
                st.latex(sp.latex(integran))

        if metode == "Integral Parsial":
            v = sp.integrate((a*x+b)**n, x)
            st.write("Gunakan rumus uv - integral v du:")
            st.latex(
                sp.latex(x*v - sp.integrate(v, x))
            )

        st.subheader("3. Hasil Integral Tak Tentu")
        st.latex(
            r"F(x)=" + sp.latex(hasil_sederhana) + "+C"
        )

        # Integral tentu
        if gunakan_batas:
            st.subheader("4. Hasil Integral Tentu")

            bawah = int(batas_bawah)
            atas = int(batas_atas)

            nilai_tentu = sp.integrate(
                integran, (x, bawah, atas)
            )

            st.latex(
                r"F(" + str(atas) + r")-F("
                + str(bawah) + r")"
            )

            st.write("Hasil perhitungan:")
            st.latex(
                sp.latex(sp.simplify(nilai_tentu))
            )
        else:
            st.subheader("4. Hasil Integral Tentu")
            st.write("Bukan integral tentu")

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
