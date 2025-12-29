import React from 'react';
import './ChatMessage.css';

/**
 * ChatMessage Component
 * Displays a single message in the chat interface
 */
const ChatMessage = ({ message, isUser, timestamp, sources = [] }) => {
    const formatTime = (date) => {
        return new Date(date).toLocaleTimeString('id-ID', {
            hour: '2-digit',
            minute: '2-digit',
        });
    };

    return (
        <div className={`message-wrapper ${isUser ? 'user-message' : 'ai-message'} fade-in`}>
            <div className="message-container">
                <div className="message-avatar">
                    {isUser ? (
                        <span className="avatar-icon">👤</span>
                    ) : (
                        <span className="avatar-icon ai-icon">⚽</span>
                    )}
                </div>

                <div className="message-content">
                    <div className="message-header">
                        <span className="message-sender">
                            {isUser ? 'Anda' : 'Football AI'}
                        </span>
                        <span className="message-time">{formatTime(timestamp)}</span>
                    </div>

                    <div className="message-bubble">
                        <p className="message-text">{message}</p>
                    </div>

                    {/* Show sources if available (for AI responses) */}
                    {!isUser && sources && sources.length > 0 && (
                        <div className="message-sources">
                            <div className="sources-header">
                                <span className="sources-icon">📚</span>
                                <span className="sources-label">Sumber Informasi:</span>
                            </div>
                            <div className="sources-list">
                                {sources.map((source, index) => (
                                    <div key={index} className="source-item">
                                        <span className="source-number">{index + 1}</span>
                                        <span className="source-text">{source}</span>
                                    </div>
                                ))}
                            </div>
                        </div>
                    )}
                </div>
            </div>
        </div>
    );
};

export default ChatMessage;
