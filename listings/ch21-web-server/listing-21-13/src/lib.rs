pub struct ThreadPool;

// ANCHOR: here
impl ThreadPool {
    /// Создаёт новый ThreadPool.
    ///
    /// Параметр size — это количество потоков в пуле.
    ///
    /// # Паника
    ///
    /// Функция `new` вызывает панику, если size равен нулю.
    pub fn new(size: usize) -> ThreadPool {
        assert!(size > 0);

        ThreadPool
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
