# Shared R setup for analysis notebooks.

required_packages <- c(
  "tidyverse",
  "lubridate",
  "scales",
  "broom"
)

missing_packages <- required_packages[!required_packages %in% rownames(installed.packages())]
if (length(missing_packages) > 0) {
  message("Missing packages: ", paste(missing_packages, collapse = ", "))
  message("Install them before knitting reports.")
}
