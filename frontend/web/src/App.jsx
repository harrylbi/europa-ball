import React, { useState, useEffect } from 'react';
import ChatContainer from './components/ChatContainer';
import { checkHealth } from './services/api';
import './App.css';

/**
 * Main App Component
 * European Football AI Chatbot
 */
function App() {
    const [isApiHealthy, setIsApiHealthy] = useState(true);
    const [isCheckingHealth, setIsCheckingHealth] = useState(true);

    // Check API health on mount
    useEffect(() => {
        const checkApiHealth = async () => {
            setIsCheckingHealth(true);
            const healthy = await checkHealth();
            setIsApiHealthy(healthy);
            setIsCheckingHealth(false);
        };

        checkApiHealth();

        // Check health every 30 seconds
        const interval = setInterval(checkApiHealth, 30000);

        return () => clearInterval(interval);
    }, []);

    return (
        <div className="app-container">
            {/* Header */}
            <header className="app-header">
                <div className="header-brand">
                    <div className="header-icon">⚽</div>
                    <div className="header-title">
                        <h1>European Football AI</h1>
                        <span className="header-subtitle">Powered by RAG & LLM</span>
                    </div>
                </div>

                <div className="header-actions">
                    {isCheckingHealth ? (
                        <div className="status-indicator">
                            <div className="status-dot pulse"></div>
                            <span>Checking...</span>
                        </div>
                    ) : (
                        <div
                            className="status-indicator"
                            style={{
                                background: isApiHealthy
                                    ? 'rgba(67, 233, 123, 0.1)'
                                    : 'rgba(245, 87, 108, 0.1)',
                                borderColor: isApiHealthy
                                    ? 'rgba(67, 233, 123, 0.3)'
                                    : 'rgba(245, 87, 108, 0.3)',
                            }}
                        >
                            <div
                                className="status-dot"
                                style={{
                                    background: isApiHealthy ? '#43e97b' : '#f5576c',
                                }}
                            ></div>
                            <span>{isApiHealthy ? 'Online' : 'Offline'}</span>
                        </div>
                    )}
                </div>
            </header>

            {/* Main Content */}
            <main className="app-main">
                {!isApiHealthy && !isCheckingHealth && (
                    <div className="api-warning">
                        <div className="warning-icon">⚠️</div>
                        <h3>Backend Tidak Terhubung</h3>
                        <p>
                            Pastikan backend FastAPI sudah berjalan di <code>http://localhost:8000</code>
                        </p>
                        <p className="warning-hint">
                            Jalankan: <code>cd backend && python run.py</code>
                        </p>
                    </div>
                )}

                <ChatContainer />
            </main>

            {/* Footer */}
            <footer className="app-footer">
                <p>
                    © 2025 European Football AI Chatbot | Built with ❤️ using React + FastAPI
                </p>
            </footer>
        </div>
    );
}

export default App;
