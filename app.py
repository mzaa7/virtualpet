
import streamlit as st
import os

# =====================================
# 1. CLASS INDUK
# =====================================

class Hewan:

    def __init__(self, nama):
        self.__nama = nama
        self.__lapar = 50
        self.__energi = 50
        self.__bahagia = 50
        self.__kebersihan = 50

    # Encapsulation: Getter menggunakan Property
    @property
    def nama(self):
        return self.__nama

    @property
    def lapar(self):
        return self.__lapar

    @property
    def energi(self):
        return self.__energi

    @property
    def bahagia(self):
        return self.__bahagia

    @property
    def kebersihan(self):
        return self.__kebersihan

    # Method Makan
    def makan(self):
        self.__lapar = max(0, self.__lapar - 20)
        return f"{self.nama} sedang makan. Nyam nyam!"

    # Method Bermain
    def bermain(self):
        if self.__energi < 15:
            return f"{self.nama} terlalu lelah untuk bermain!"

        self.__bahagia = min(100, self.__bahagia + 20)
        self.__energi = max(0, self.__energi - 15)
        self.__lapar = min(100, self.__lapar + 10)

        return f"{self.nama} sangat senang bermain!"

    # Method Tidur
    def tidur(self):
        self.__energi = min(100, self.__energi + 30)
        self.__lapar = min(100, self.__lapar + 5)
        return f"{self.nama} sedang tidur. Zzz..."

    # Method Mandi
    def mandi(self):
        self.__kebersihan = min(100, self.__kebersihan + 20)
        self.__bahagia = min(100, self.__bahagia + 20)
        return f"{self.nama} sedang mandi."

    # Method Polymorphism
    def suara(self):
        return "Hewan mengeluarkan suara."


# =====================================
# 2. CLASS TURUNAN
# =====================================

class Kucing(Hewan):

    def suara(self):
        return "Meowww!"


class Anjing(Hewan):

    def suara(self):
        return "Guk guk!"


class Kelinci(Hewan):

    def suara(self):
        return "Cit cit!"


class Burung(Hewan):

    def suara(self):
        return "Ka kaw!"


# =====================================
# 3. KONFIGURASI STREAMLIT
# =====================================

st.set_page_config(
    page_title="Virtual Pet Simulator",
    page_icon="🐾",
    layout="centered"
)

st.title("🐾 Virtual Pet Simulator")
st.write("Selamat datang di dunia hewan peliharaan virtual!")
st.write("Rawat hewanmu agar selalu sehat dan bahagia.")
st.divider()


# =====================================
# 4. DATA HEWAN
# =====================================

daftar_hewan = {
    "Kucing": {
        "class": Kucing,
        "gambar": "🐱",
        "audio": "audio/kucing.mp3"
    },

    "Anjing": {
        "class": Anjing,
        "gambar": "🐶",
        "audio": "audio/anjing.mp3"
    },

    "Kelinci": {
        "class": Kelinci,
        "gambar": "🐰",
        "audio": "audio/kelinci.mp3"
    },

    "Burung": {
        "class": Burung,
        "gambar": "🐦",
        "audio": "audio/burung.mp3"
    }
}


# =====================================
# 5. FUNGSI MEMUTAR AUDIO
# =====================================

def putar_suara(jenis):

    lokasi_audio = daftar_hewan[jenis]["audio"]

    if os.path.exists(lokasi_audio):

        with open(lokasi_audio, "rb") as file:
            audio_bytes = file.read()

        st.audio(
            audio_bytes,
            format="audio/mp3",
            autoplay=True
        )

    else:
        st.warning(
            f"File suara {jenis} tidak ditemukan. "
            f"Periksa folder {lokasi_audio}"
        )


# =====================================
# 6. MEMILIH DAN MEMBUAT HEWAN
# =====================================

if "pet" not in st.session_state:

    st.subheader("🐾 Buat Hewan Peliharaanmu")

    jenis = st.selectbox(
        "Pilih jenis hewan:",
        list(daftar_hewan.keys())
    )

    nama = st.text_input(
        "Masukkan nama hewan:",
        placeholder="Contoh: Mochi"
    )

    if st.button(
        "Buat Hewan Peliharaan",
        use_container_width=True
    ):

        if nama.strip():

            kelas_hewan = daftar_hewan[jenis]["class"]

            pet = kelas_hewan(nama.strip())

            st.session_state.pet = pet
            st.session_state.jenis_pet = jenis
            st.session_state.pesan = (
                f"Selamat! {nama.strip()} sekarang menjadi "
                "hewan peliharaanmu!"
            )

            st.rerun()

        else:
            st.warning("Silakan masukkan nama hewan!")


# =====================================
# 7. DASHBOARD HEWAN
# =====================================

else:

    pet = st.session_state.pet
    jenis = st.session_state.jenis_pet

    if "pesan" not in st.session_state:
        st.session_state.pesan = "Hewanmu siap bermain!"

    st.subheader(f"🐾 Halo, {pet.nama}!")

    # Tampilan hewan
    gambar = daftar_hewan[jenis]["gambar"]

    st.markdown(
        f"<h1 style='text-align:center;font-size:100px;'>"
        f"{gambar}</h1>",
        unsafe_allow_html=True
    )

    st.write(f"Jenis hewan: **{jenis}**")

    st.divider()


    # =================================
    # 8. SUARA HEWAN
    # =================================

    st.subheader("🔊 Suara Hewan")

    col1, col2 = st.columns(2)

    with col1:
        st.info(f"Suara {jenis}: {pet.suara()}")

    with col2:
        if st.button(
            "🔊 Dengarkan Suara",
            use_container_width=True
        ):
            putar_suara(jenis)

    st.divider()


    # =================================
    # 9. STATUS HEWAN
    # =================================

    st.subheader("📊 Kondisi Hewan")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("🍖 Lapar", f"{pet.lapar}%")
        st.progress(pet.lapar / 100)

    with col2:
        st.metric("⚡ Energi", f"{pet.energi}%")
        st.progress(pet.energi / 100)

    with col3:
        st.metric("🛁 Kebersihan", f"{pet.kebersihan}%")
        st.progress(pet.kebersihan / 100)

    with col4:
        st.metric("❤️ Bahagia", f"{pet.bahagia}%")
        st.progress(pet.bahagia / 100)

    st.divider()


    # =================================
    # 10. AKTIVITAS HEWAN
    # =================================

    st.subheader("🎮 Ayo Rawat Hewanmu!")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if st.button("🍖 Makan", use_container_width=True):

            st.session_state.pesan = pet.makan()

            putar_suara(jenis)

            st.rerun()

    with col2:
        if st.button("⚽ Bermain", use_container_width=True):

            st.session_state.pesan = pet.bermain()

            putar_suara(jenis)

            st.rerun()

    with col3:
        if st.button("💤 Tidur", use_container_width=True):

            st.session_state.pesan = pet.tidur()

            putar_suara(jenis)

            st.rerun()

    with col4:
        if st.button("🛁 Mandi", use_container_width=True):

            st.session_state.pesan = pet.mandi()

            putar_suara(jenis)

            st.rerun()

    st.success(st.session_state.pesan)


    # =================================
    # 11. STATUS KESEJAHTERAAN
    # =================================

    st.divider()

    st.subheader("🏆 Status Kesejahteraan")

    if pet.lapar >= 80:

        st.warning(
            "Hewanmu sangat lapar! Segera beri makan."
        )

    elif pet.energi <= 20:

        st.warning(
            "Hewanmu kelelahan! Ajak tidur."
        )

    elif pet.kebersihan <= 20:

        st.warning(
            "Hewanmu sangat kotor! Segera mandikan."
        )

    elif pet.bahagia < 30:

        st.warning(
            "Hewanmu kurang bahagia! Ajak bermain."
        )

    elif pet.bahagia >= 80:

        st.success(
            "Hewanmu sangat bahagia! Pertahankan!"
        )

    else:

        st.info(
            "Hewanmu dalam kondisi cukup baik. Terus rawat!"
        )


    # =================================
    # 12. RESET PERMAINAN
    # =================================

    st.divider()

    if st.button(
        "🔄 Mulai Petualangan Baru",
        use_container_width=True
    ):

        del st.session_state.pet
        del st.session_state.jenis_pet

        st.session_state.pesan = ""

        st.rerun()
