import React, { useState } from 'react';
import './ChatInput.css';

/**
 * ChatInput Component
 * Input field and send button for user messages
 */
const ChatInput = ({ onSendMessage, disabled = false }) => {
    const [message, setMessage] = useState('');

    const handleSubmit = (e) => {
        e.preventDefault();

        const trimmedMessage = message.trim();
        if (trimmedMessage && !disabled) {
            onSendMessage(trimmedMessage);
            setMessage('');
        }
    };

    const handleKeyPress = (e) => {
        // Send on Enter, but allow Shift+Enter for new lines
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSubmit(e);
        }
    };

    return (
        <form className="chat-input-container" onSubmit={handleSubmit}>
            <div className="input-wrapper glass-effect">
                <button
                    type="button"
                    className="emoji-button"
                    title="Contoh pertanyaan"
                    onClick={() => setMessage('Siapa pencetak gol terbanyak di Premier League musim ini?')}
                >
                    💡
                </button>

                <textarea
                    className="chat-input"
                    placeholder="Tanyakan apa saja tentang sepak bola Eropa..."
                    value={message}
                    onChange={(e) => setMessage(e.target.value)}
                    onKeyPress={handleKeyPress}
                    disabled={disabled}
                    rows="1"
                />

                <button
                    type="submit"
                    className="send-button"
                    disabled={disabled || !message.trim()}
                    title="Kirim pesan"
                >
                    {disabled ? (
                        <span className="loading-spinner">⏳</span>
                    ) : (
                        <span className="send-icon">🚀</span>
                    )}
                </button>
            </div>

            {/* Quick action suggestions */}
            <div className="quick-actions">
                <button
                    type="button"
                    className="quick-action-btn"
                    onClick={() => setMessage('Bagaimana performa Real Madrid musim ini?')}
                    disabled={disabled}
                >
                    ⚽ Real Madrid
                </button>
                <button
                    type="button"
                    className="quick-action-btn"
                    onClick={() => setMessage('Siapa pemain terbaik di Liga Inggris?')}
                    disabled={disabled}
                >
                    🏆 Liga Inggris
                </button>
                <button
                    type="button"
                    className="quick-action-btn"
                    onClick={() => setMessage('Statistik Haaland vs Mbappe')}
                    disabled={disabled}
                >
                    📊 Statistik
                </button>
            </div>
        </form>
    );
};

export default ChatInput;
