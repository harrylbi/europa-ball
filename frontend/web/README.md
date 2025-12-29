# European Football AI Chatbot - Frontend

Frontend web application untuk European Football AI Chatbot menggunakan React + Vite.

## 🎨 Features

- **Modern UI/UX** dengan dark theme dan gradient effects
- **Real-time chat** dengan typing indicators
- **Responsive design** untuk semua device
- **Quick action buttons** untuk pertanyaan populer
- **Source citations** untuk transparansi informasi
- **Auto-scroll** ke pesan terbaru
- **Health check** untuk status backend

## 🚀 Teknologi

- **React 18** - UI Framework
- **Vite** - Build tool & dev server
- **CSS3** - Styling dengan custom properties
- **REST API** - Komunikasi dengan FastAPI backend

## 📦 Installation

1. Install dependencies:
```bash
npm install
```

2. Copy environment file:
```bash
cp .env.example .env
```

3. Sesuaikan `.env` jika diperlukan:
```env
VITE_API_BASE_URL=http://localhost:8000
```

## 🎮 Development

Jalankan development server:

```bash
npm run dev
```

Aplikasi akan berjalan di `http://localhost:5173`

## 🏗️ Build for Production

```bash
npm run build
```

File hasil build akan ada di folder `dist/`

Preview production build:

```bash
npm run preview
```

## 🎯 Cara Menggunakan

1. **Pastikan backend sudah running** di `http://localhost:8000`
   ```bash
   cd ../../backend
   python run.py
   ```

2. **Jalankan frontend**:
   ```bash
   npm run dev
   ```

3. **Buka browser** di `http://localhost:5173`

4. **Mulai bertanya** tentang sepak bola Eropa!

## 💬 Contoh Pertanyaan

- "Siapa pencetak gol terbanyak di Premier League musim ini?"
- "Bagaimana performa Real Madrid musim ini?"
- "Statistik pertandingan terakhir Manchester City"
- "Berita transfer terbaru di Liga Champions"

## 🎨 Design System

Aplikasi menggunakan design system yang konsisten dengan:

- **Colors**: Purple & blue gradients (#667eea, #764ba2)
- **Typography**: Inter font family
- **Spacing**: Consistent spacing scale
- **Animations**: Smooth transitions & micro-interactions
- **Dark theme**: Premium dark background

## 📁 Struktur Folder

```
src/
├── components/          # React components
│   ├── ChatContainer.jsx    # Main chat container
│   ├── ChatMessage.jsx      # Message component
│   ├── ChatInput.jsx        # Input component
│   └── *.css               # Component styles
├── services/           # API services
│   └── api.js             # API client
├── App.jsx             # Root component
├── App.css             # App-level styles
├── main.jsx            # Entry point
└── index.css           # Global styles & design system
```

## 🔧 Troubleshooting

### Backend tidak terhubung
Jika muncul pesan "Backend Tidak Terhubung":
1. Pastikan backend running di `http://localhost:8000`
2. Cek health endpoint: `http://localhost:8000/health`
3. Periksa CORS settings di backend

### Port sudah digunakan
Ubah port di `vite.config.js`:
```js
server: {
  port: 3000, // Ganti dengan port lain
}
```

## 📝 License

MIT License - Created for AI Course Project

## 👨‍💻 Developer

Built with ❤️ using React + Vite
