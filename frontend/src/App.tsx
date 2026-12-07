import './App.css'

function App() {
  return (
    <main className="welcome">
      <div className="cup" aria-hidden="true">☕</div>
      <p className="eyebrow">Virtual Café World</p>
      <h1>打造你的虛擬咖啡店</h1>
      <p className="intro">
        管理配方、追蹤原料成本，模擬不同時間點的營運狀況。
      </p>
      <div className="status">
        <span className="status-dot" />
        系統準備中
      </div>
    </main>
  )
}

export default App
