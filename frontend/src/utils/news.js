const MONTHS = ['yanvar', 'fevral', 'mart', 'aprel', 'may', 'iyun', 'iyul', 'avgust', 'sentabr', 'oktabr', 'noyabr', 'dekabr']
const DAYS = ['Yakshanba', 'Dushanba', 'Seshanba', 'Chorshanba', 'Payshanba', 'Juma', 'Shanba']
const two = (n) => String(n).padStart(2, '0')

export const fmtTime = (iso) => { const d = new Date(iso); return `${two(d.getHours())}:${two(d.getMinutes())}` }
export const fmtDate = (iso) => { const d = new Date(iso); return `${d.getDate()} ${MONTHS[d.getMonth()]}, ${d.getFullYear()}` }
export const today = () => { const d = new Date(); return `${DAYS[d.getDay()]}, ${d.getDate()} ${MONTHS[d.getMonth()]} ${d.getFullYear()}` }
export const fmtViews = (n) => (n >= 1000 ? `${(n / 1000).toFixed(1).replace('.0', '')} ming` : String(n))

// Rasm yo'q maqolalar uchun bo'lim bo'yicha gradient muqova
const COVERS = [
  'from-slate-700 to-slate-900', 'from-red-600 to-rose-900', 'from-blue-600 to-indigo-900',
  'from-emerald-600 to-teal-900', 'from-amber-500 to-orange-800', 'from-violet-600 to-purple-900',
]
export const coverClass = (a) => COVERS[(a?.category?.id || 0) % COVERS.length]
