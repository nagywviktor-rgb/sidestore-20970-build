"""Keep the initial request's serial header consistent with its client data."""
from pathlib import Path
import sys

auth = Path(sys.argv[1]) / "Sources/DeveloperPortal/Authentication.swift"
source = auth.read_text(encoding="utf-8")
start = source.index("func makeAuthenticationRequest(")
end = source.index("func sendAuthenticationRequest(", start)
method = source[start:end].rstrip()
anchor = '"X-MMe-Client-Info": anisetteData.clientInfo,'
header = '"X-Apple-I-SRL-NO": anisetteData.serialNumber,'
if method.count(anchor) != 1 or "X-Apple-I-SRL-NO" in method:
    raise ValueError("Unexpected upstream request builder")
indent = method.split(anchor)[0].split("\n")[-1]
updated = method.replace(anchor, anchor + "\n" + indent + header)
auth.write_text(source.replace(method, updated), encoding="utf-8")

# Exercise the actual method with synthetic dependencies, no account or network.
Path(sys.argv[2]).write_text("""
import Foundation
enum Constants {
    enum URLs { static let grandSlamAuth = URL(string: "https://example.invalid/")! }
}
struct AnisetteData { let serialNumber: String; let clientInfo = "sample" }
struct TestHeaders {
    let clientBundleID = "example.test"
    let clientAppName = "test"
    let headerVersion = "1"
    let userAgent = "test"
}
struct Headers { let grandSlam = TestHeaders() }
let customHeaders = Headers()
""" + updated + """

let field = "X-Apple-I-SRL-NO"
for operation in ["init", "complete"] {
    for value in ["TEST-A", "TEST-B"] {
        let request = try makeAuthenticationRequest(
            parameters: ["o": operation, "cpd": [field: value]],
            anisetteData: AnisetteData(serialNumber: value))
        let payload = try PropertyListSerialization.propertyList(
            from: request.httpBody!, format: nil) as! [String: Any]
        let inner = payload["Request"] as! [String: Any]
        let info = inner["cpd"] as! [String: String]
        precondition(info[field] == value)
        precondition(request.value(forHTTPHeaderField: field) == value)
        precondition(request.value(forHTTPHeaderField: "X-Apple-Client-App-Name") == "test")
        precondition(request.value(forHTTPHeaderField: "X-Apple-I-Client-Bundle-Id") == "example.test")
    }
}
print("Four offline request checks passed")
""", encoding="utf-8")
