use proc_macro::TokenStream;
use quote::quote;

#[proc_macro_derive(HelloMacro)]
pub fn hello_macro_derive(input: TokenStream) -> TokenStream {
    // Создаёт представление Rust кода в виде синтаксического дерева,
    // которым мы можем манипулировать.
    let ast = syn::parse(input).unwrap();

    // Строит реализацию трейта.
    impl_hello_macro(&ast)
}
