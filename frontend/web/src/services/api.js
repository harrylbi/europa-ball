/**
 * API Service for Football AI Chatbot
 * Handles all communication with the FastAPI backend
 */

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

/**
 * Send a chat message to the AI backend
 * @param {string} message - The user's message
 * @param {string} sessionId - Optional session ID for conversation context
 * @returns {Promise<Object>} - Response from the API
 */
export async function sendChatMessage(message, sessionId = null) {
  try {
    const response = await fetch(`${API_BASE_URL}/api/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        message: message,
        session_id: sessionId,
      }),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Failed to send message');
    }

    return await response.json();
  } catch (error) {
    console.error('Error sending chat message:', error);
    throw error;
  }
}

/**
 * Check if the API is healthy and available
 * @returns {Promise<boolean>} - True if API is healthy
 */
export async function checkHealth() {
  try {
    const response = await fetch(`${API_BASE_URL}/health`);
    return response.ok;
  } catch (error) {
    console.error('Error checking API health:', error);
    return false;
  }
}

/**
 * Get conversation history for a session
 * @param {string} sessionId - The session ID
 * @returns {Promise<Array>} - Array of messages
 */
export async function getConversationHistory(sessionId) {
  try {
    const response = await fetch(`${API_BASE_URL}/api/history/${sessionId}`);

    if (!response.ok) {
      throw new Error('Failed to fetch conversation history');
    }

    return await response.json();
  } catch (error) {
    console.error('Error fetching conversation history:', error);
    throw error;
  }
}

/**
 * Clear conversation history for a session
 * @param {string} sessionId - The session ID
 * @returns {Promise<Object>} - Response from the API
 */
export async function clearConversation(sessionId) {
  try {
    const response = await fetch(`${API_BASE_URL}/api/clear/${sessionId}`, {
      method: 'DELETE',
    });

    if (!response.ok) {
      throw new Error('Failed to clear conversation');
    }

    return await response.json();
  } catch (error) {
    console.error('Error clearing conversation:', error);
    throw error;
  }
}
