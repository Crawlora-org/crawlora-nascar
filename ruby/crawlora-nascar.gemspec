require_relative "lib/crawlora/nascar/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-nascar"
  spec.version = Crawlora::Nascar::VERSION
  spec.summary = "NASCAR API client for Crawlora (18 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted NASCAR API. Access race schedules, tracks, weekend results, driver standings, and lap data. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-nascar", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-nascar/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
