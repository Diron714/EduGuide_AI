/**
 * EduGuide AI Agent - API Service
 * Handles all communication with the FastAPI backend
 */

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

/**
 * Send a chat message to the AI agent
 * @param {string} message - User's message
 * @param {Array} context - Previous conversation context (optional)
 * @returns {Promise<Object>} Response from the AI agent
 */
export const sendChatMessage = async (message, context = []) => {
  try {
    const response = await fetch(`${API_URL}/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        message: message,
        context: context,
      }),
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();
    return data;
  } catch (error) {
    console.error('Error sending chat message:', error);
    throw error;
  }
};

/**
 * Check API health
 * @returns {Promise<Object>} Health status
 */
export const checkHealth = async () => {
  try {
    const response = await fetch(`${API_URL}/health`);
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    return await response.json();
  } catch (error) {
    console.error('Error checking health:', error);
    throw error;
  }
};

/**
 * Get all universities
 * @returns {Promise<Array>} List of universities
 */
export const getUniversities = async () => {
  try {
    const response = await fetch(`${API_URL}/universities`);
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    return await response.json();
  } catch (error) {
    console.error('Error fetching universities:', error);
    throw error;
  }
};

