// ANCHOR: here
use std::thread;

pub struct ThreadPool {
    threads: Vec<thread::JoinHandle<()>>,
}

impl ThreadPool {
    // --snip--
    // ANCHOR_END: here
    /// Создаёт новый ThreadPool.
    ///
    /// Параметр size — это количество потоков в пуле.
    ///
    /// # Паника
    ///
    /// Функция `new` вызывает панику, если size равен нулю.
    // ANCHOR: here
    pub fn new(size: usize) -> ThreadPool {
        assert!(size > 0);

        let mut threads = Vec::with_capacity(size);

        for _ in 0..size {
            // создаём потоки и сохраняем их в векторе
        }

        ThreadPool { threads }
    }
    // --snip--
    // ANCHOR_END: here

    pub fn execute<F>(&self, f: F)
    where
        F: FnOnce() + Send + 'static,
    {
    }
    // ANCHOR: here
}
// ANCHOR_END: here
