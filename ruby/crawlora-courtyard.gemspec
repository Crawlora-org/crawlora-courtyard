require_relative "lib/crawlora/courtyard/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-courtyard"
  spec.version = Crawlora::Courtyard::VERSION
  spec.summary = "Courtyard API client for Crawlora (28 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Courtyard API. Access collectible marketplace listings, offers, recent sales, vault activity, and price guides. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-courtyard", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-courtyard/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
