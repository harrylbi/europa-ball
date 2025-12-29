import { useState, useRef, useEffect } from 'react';
import { api } from '../services/api';
import './Chat.css';

const LEAGUES = [
    'All Leagues',
    'Premier League',
    'La Liga',
    'Serie A',
    'Bundesliga',
    'Ligue 1',
    'Champions League',
];

const EXAMPLE_QUESTIONS = [
    'Siapa top scorer Premier League musim ini?',
    'Bagaimana klasemen La Liga saat ini?',
    'Berapa kali Real Madrid vs Barcelona bertemu musim ini?',
    'Statistik Manchester United musim ini?',
    'Formasi yang digunakan Bayern Munich?',
];

export default function Chat() {
    const [messages, setMessages] = useState([
        {
            role: 'assistant',
            content: 'Halo! 👋 Saya adalah European Football AI Assistant. Tanyakan apa saja tentang sepak bola Eropa!',
            timestamp: new Date(),
        },
    ]);
    const [input, setInput] = useState('');
    const [loading, setLoading] = useState(false);
    const [selectedLeague, setSelectedLeague] = useState('All Leagues');
    const [stats, setStats] = useState(null);
    const messagesEndRef = useRef(null);

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    };

    useEffect(() => {
        scrollToBottom();
    }, [messages]);

    useEffect(() => {
        // Load stats on mount
        loadStats();
    }, []);

    const loadStats = async () => {
        try {
            const data = await api.getStats();
            setStats(data);
        } catch (error) {
            console.error('Failed to load stats:', error);
        }
    };

    const handleSend = async () => {
        if (!input.trim() || loading) return;

        const userMessage = {
            role: 'user',
            content: input,
            timestamp: new Date(),
        };

        setMessages((prev) => [...prev, userMessage]);
        setInput('');
        setLoading(true);

        try {
            const filters = {};
            if (selectedLeague !== 'All Leagues') {
                filters.league = selectedLeague;
            }

            const response = await api.sendMessage(input, filters);

            const assistantMessage = {
                role: 'assistant',
                content: response.response,
                sources: response.sources,
                metadata: response.metadata,
                timestamp: new Date(),
            };

            setMessages((prev) => [...prev, assistantMessage]);
        } catch (error) {
            const errorMessage = {
                role: 'assistant',
                content: `❌ Maaf, terjadi kesalahan: ${error.message}. Pastikan backend sudah berjalan.`,
                timestamp: new Date(),
                isError: true,
            };
            setMessages((prev) => [...prev, errorMessage]);
        } finally {
            setLoading(false);
        }
    };

    const handleKeyPress = (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSend();
        }
    };

    const handleExampleClick = (question) => {
        setInput(question);
    };

    return (
        <div className="chat-container">
            {/* Header */}
            <div className="chat-header">
                <div className="header-content">
                    <div className="header-title">
                        <span className="icon">⚽</span>
                        <h1>European Football AI</h1>
                    </div>
                    <div className="header-stats">
                        {stats && (
                            <>
                                <span className="stat-badge">
                                    🤖 {stats.llm_provider}
                                </span>
                                <span className="stat-badge">
                                    📚 {stats.vector_db?.total_documents || 0} docs
                                </span>
                            </>
                        )}
                    </div>
                </div>
            </div>

            {/* League Filter */}
            <div className="league-filter">
                <label>Filter Liga:</label>
                <select
                    value={selectedLeague}
                    onChange={(e) => setSelectedLeague(e.target.value)}
                    className="league-select"
                >
                    {LEAGUES.map((league) => (
                        <option key={league} value={league}>
                            {league}
                        </option>
                    ))}
                </select>
            </div>

            {/* Messages */}
            <div className="messages-container">
                {messages.map((message, index) => (
                    <div
                        key={index}
                        className={`message ${message.role} ${message.isError ? 'error' : ''}`}
                    >
                        <div className="message-avatar">
                            {message.role === 'user' ? '👤' : '🤖'}
                        </div>
                        <div className="message-content">
                            <div className="message-text">{message.content}</div>

                            {message.sources && message.sources.length > 0 && (
                                <div className="message-sources">
                                    <details>
                                        <summary>📚 Sumber ({message.sources.length})</summary>
                                        <div className="sources-list">
                                            {message.sources.map((source, idx) => (
                                                <div key={idx} className="source-item">
                                                    <div className="source-header">
                                                        <span className="source-type">{source.type}</span>
                                                        <span className="source-league">{source.league}</span>
                                                        <span className="source-relevance">
                                                            {(source.relevance * 100).toFixed(0)}%
                                                        </span>
                                                    </div>
                                                    <div className="source-preview">{source.text_preview}</div>
                                                </div>
                                            ))}
                                        </div>
                                    </details>
                                </div>
                            )}

                            <div className="message-timestamp">
                                {message.timestamp.toLocaleTimeString('id-ID', {
                                    hour: '2-digit',
                                    minute: '2-digit',
                                })}
                            </div>
                        </div>
                    </div>
                ))}

                {loading && (
                    <div className="message assistant">
                        <div className="message-avatar">🤖</div>
                        <div className="message-content">
                            <div className="typing-indicator">
                                <span></span>
                                <span></span>
                                <span></span>
                            </div>
                        </div>
                    </div>
                )}

                <div ref={messagesEndRef} />
            </div>

            {/* Example Questions */}
            {messages.length === 1 && (
                <div className="example-questions">
                    <p className="example-title">💡 Contoh pertanyaan:</p>
                    <div className="example-list">
                        {EXAMPLE_QUESTIONS.map((question, index) => (
                            <button
                                key={index}
                                className="example-button"
                                onClick={() => handleExampleClick(question)}
                            >
                                {question}
                            </button>
                        ))}
                    </div>
                </div>
            )}

            {/* Input */}
            <div className="chat-input-container">
                <div className="chat-input-wrapper">
                    <textarea
                        className="chat-input"
                        placeholder="Tanyakan tentang sepak bola Eropa..."
                        value={input}
                        onChange={(e) => setInput(e.target.value)}
                        onKeyPress={handleKeyPress}
                        rows={1}
                        disabled={loading}
                    />
                    <button
                        className="send-button"
                        onClick={handleSend}
                        disabled={!input.trim() || loading}
                    >
                        {loading ? '⏳' : '📤'}
                    </button>
                </div>
            </div>
        </div>
    );
}
