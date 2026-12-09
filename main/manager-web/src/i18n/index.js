import Vue from 'vue';
import VueI18n from 'vue-i18n';
import zhCN from './zh_CN';
import zhTW from './zh_TW';
import en from './en';
import de from './de';
import vi from './vi';
import ptBR from './pt_BR';
import ar from './ar';

import enLocale from 'element-ui/lib/locale/lang/en';
import zhLocale from 'element-ui/lib/locale/lang/zh-CN';
import twLocale from 'element-ui/lib/locale/lang/zh-TW';
import deLocale from 'element-ui/lib/locale/lang/de';
import viLocale from 'element-ui/lib/locale/lang/vi';
import ptBRLocale from 'element-ui/lib/locale/lang/pt-br';
import arLocale from 'element-ui/lib/locale/lang/ar';

Vue.use(VueI18n);

// دالة مساعدة لضبط اتجاه الصفحة (RTL للعربية و LTR لباقي اللغات)
const applyDirection = (lang) => {
  const isRtl = lang === 'ar';
  document.documentElement.setAttribute('dir', isRtl ? 'rtl' : 'ltr');
  document.documentElement.setAttribute('lang', lang);
};

// جلب اللغة المحفوظة أو افتراض العربية
const getDefaultLanguage = () => {
  const savedLang = localStorage.getItem('userLanguage');
  if (savedLang) {
    return savedLang;
  }
  const browserLang = navigator.language || navigator.userLanguage;
  if (browserLang.indexOf('ar') === 0) {
    return 'ar';
  }
  if (browserLang.indexOf('zh') === 0) {
    if (browserLang === 'zh-TW' || browserLang === 'zh-HK' || browserLang === 'zh-MO') {
      return 'zh_TW';
    }
    return 'zh_CN';
  }
  if (browserLang.indexOf('de') === 0) {
    return 'de';
  }
  if (browserLang.indexOf('vi') === 0) {
    return 'vi';
  }
  if (browserLang === 'pt-BR' || browserLang === 'pt') {
    return 'pt_BR';
  }
  return 'ar'; // جعل العربية هي اللغة الافتراضية للوحة التحكم
};

const initialLang = getDefaultLanguage();
applyDirection(initialLang);

const i18n = new VueI18n({
  locale: localStorage.getItem('locale') || 'ar',
  fallbackLocale: 'en',
  messages: {
    ar,
    'zh_CN': { ...zhLocale, ...zhCN },
    'zh_TW': { ...twLocale, ...zhTW },
    'en': { ...en, ...enLocale },
    'de': { ...de, ...deLocale },
    'vi': { ...vi, ...viLocale },
    'pt_BR': { ...ptBR, ...ptBRLocale },
    'ar': { ...ar, ...arLocale }
  }
});

export default i18n;

// دالة التبديل بين اللغات مع تحديث الاتجاه فوراً
export const changeLanguage = (lang) => {
  i18n.locale = lang;
  localStorage.setItem('userLanguage', lang);
  applyDirection(lang);
  Vue.prototype.$eventBus.$emit('languageChanged', lang);
};
