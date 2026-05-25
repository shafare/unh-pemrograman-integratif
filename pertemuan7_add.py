import streamlit as st
import sqlite3
import pandas as pd

# koneksi ke database
conn = sqlite3.connect('kampus.db')
cursor = conn.cursor()

# buat tabel
cursor.execute('''
CREATE TABLE IF NOT EXISTS mahasiswa (
    nim TEXT,
    nama TEXT,
    jurusan TEXT,
    tanggal_lahir DATE
)
''')

# session state untuk show/hide dataframe
if 'show_data' not in st.session_state:
    st.session_state.show_data = False

# form input data mahasiswa
with st.form('form_mahasiswa', clear_on_submit=True):
    st.subheader('Form Input Data Mahasiswa')
    nim = st.text_input(
        label='NIM',
        placeholder='Masukkan NIM',
    )
    
    nama = st.text_input(
        label = 'Nama', 
        placeholder='Masukkan nama lengkap'
    )

    jurusan = st.selectbox(
        label='Jurusan', 
        options=['TI', 'SI', 'Teknosi'],
        index=None,
        placeholder='Pilih jurusan'
    )

    tanggal_lahir = st.date_input(
        label='Tanggal Lahir',
        min_value=pd.to_datetime('1900-01-01'),
        max_value=pd.to_datetime('2024-12-31'),
        value=pd.to_datetime('2000-01-01')
    )

    # validasi input dan simpan data
    if st.form_submit_button('Simpan'):
        if nim == '' and nama == '' and jurusan == None:
            st.warning('Nama, NIM, dan Jurusan belum diisi')
        elif nama == '':
            st.warning('Nama belum diisi')
        elif nim == '':
            st.warning('NIM belum diisi')
        elif jurusan == None:
            st.warning('Jurusan belum diisi')
        else:
            cursor.execute(
                "INSERT INTO mahasiswa VALUES (?, ?, ?, ?)",
                (nim, nama, jurusan, tanggal_lahir)
            )
            conn.commit()
            st.success('Data berhasil disimpan')

# tombol tampil/sembunyi data
col1, col2 = st.columns(2)

with col1:
    if st.button(
        'Tampilkan Data',
        use_container_width=True
    ):
        st.session_state.show_data = True

with col2:
    if st.button(
        'Sembunyikan Data',
        use_container_width=True
    ):
        st.session_state.show_data = False

# mengambil dan menampilkan data
if st.session_state.show_data:
    cursor.execute("SELECT * FROM mahasiswa")
    data = cursor.fetchall()

    if data:
        df = pd.DataFrame(data, columns=['NIM', 'Nama', 'Jurusan', 'Tanggal Lahir'])
        df.index = range(1, len(df) + 1)
        st.subheader('Data Mahasiswa')
        st.dataframe(df)
    else:
        st.warning('Belum ada data mahasiswa yang disimpan.')