import React from 'react';
import Header from './components/Header';
import ChatContainer from './components/ChatContainer';
import { useChat } from './hooks/useChat';
import './styles/variables.css';
import './styles/components.css';
import './styles/animations.css';
import './App.css';

/**
 * Main App Component
 * EduGuide AI Agent - Frontend Application
 */
function App() {
  const { messages, isLoading, error, sendMessage, messagesEndRef } = useChat();

  return (
    <div className="App">
      <Header />
      <main className="main-content">
        <ChatContainer
          messages={messages}
          isLoading={isLoading}
          onSendMessage={sendMessage}
          messagesEndRef={messagesEndRef}
        />
        {error && (
          <div className="error-message" role="alert">
            {error}
          </div>
        )}
      </main>
    </div>
  );
}

export default App;

