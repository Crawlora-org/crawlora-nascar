use crawlora_nascar::{Client, ModelNascarResponseDoc, NascarTracksParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.nascar.tracks(Default::default()).await?;
    let data: ModelNascarResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
