class WebSocketService {
    private socket: WebSocket | null = null;
    private listeners: { [key: string]: Function[] } = {};

    constructor(url: string) {
        this.connect(url);
    }

    private connect(url: string) {
        this.socket = new WebSocket(url);

        this.socket.onopen = () => {
            console.log('WebSocket connection established');
        };

        this.socket.onmessage = (event: MessageEvent) => {
            const data = JSON.parse(event.data as string);
            this.notifyListeners(data.type, data.payload);
        };

        this.socket.onclose = () => {
            console.log('WebSocket connection closed');
            // Optionally, implement reconnection logic here
        };

        this.socket.onerror = (event: Event) => {
            console.error('WebSocket error:', event);
        };
    }

    public sendMessage(type: string, payload: any) {
        if (this.socket && this.socket.readyState === WebSocket.OPEN) {
            const message = JSON.stringify({ type, payload });
            this.socket.send(message);
        } else {
            console.error('WebSocket is not open. Message not sent:', payload);
        }
    }

    public addListener(type: string, listener: Function) {
        if (!this.listeners[type]) {
            this.listeners[type] = [];
        }
        this.listeners[type].push(listener);
    }

    private notifyListeners(type: string, payload: any) {
        if (this.listeners[type]) {
            this.listeners[type].forEach((listener) => listener(payload));
        }
    }
}

export default WebSocketService;