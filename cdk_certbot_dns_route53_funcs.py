"""مولّد تلقائياً — مكتبة cdk_certbot_dns_route53 لـ APL.

مكتبة cdk_certbot_dns_route53 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cdk_certbot_dns_route53، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CDK_CERTBOT_DNS_ROUTE53_FUNCS = {
    "كدك_سيرتبوت_دنس_راوت_53_سيرتبوت_خيارات": "cdk_certbot_dns_route53.CertbotOptions",
    "كدك_سيرتبوت_دنس_راوت_53_سيرتبوت_دنس_راوت_53_جوب_بروبس": "cdk_certbot_dns_route53.CertbotDnsRoute53JobProps",
    "كدك_سيرتبوت_دنس_راوت_53_سيرتبوت_دنس_راوت_53_جوب_بيثون": "cdk_certbot_dns_route53.CertbotDnsRoute53JobPython",
    "كدك_سيرتبوت_دنس_راوت_53_لامبدا_بيثون_فونكتيون": "cdk_certbot_dns_route53.LambdaPythonFunction",
    "كدك_سيرتبوت_دنس_راوت_53_لامبدا_فونكتيون_بروبس": "cdk_certbot_dns_route53.LambdaFunctionProps",
}

CDK_CERTBOT_DNS_ROUTE53_CONSTS = {
}

IMPORT_MODULES = ['cdk_certbot_dns_route53']
IMPORT_CHECK = r"(?<![\w.])(?:cdk_certbot_dns_route53)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CDK_CERTBOT_DNS_ROUTE53_HELP = [
    "# cdk_certbot_dns_route53 - مكتبة cdk_certbot_dns_route53 للغة APL",
]

_CDK_CERTBOT_DNS_ROUTE53_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cdk_certbot_dns_route53_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CDK_CERTBOT_DNS_ROUTE53_CONSTS:
        return CDK_CERTBOT_DNS_ROUTE53_CONSTS[word]
    if word in CDK_CERTBOT_DNS_ROUTE53_FUNCS:
        return CDK_CERTBOT_DNS_ROUTE53_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CDK_CERTBOT_DNS_ROUTE53_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CDK_CERTBOT_DNS_ROUTE53_TOKEN.sub(_cdk_certbot_dns_route53_replace, text)
