import { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { useInView } from 'react-intersection-observer';
import {
  PhoneIcon,
  CheckBadgeIcon,
  CircleStackIcon,
  ShieldCheckIcon,
  TrophyIcon,
  MegaphoneIcon,
  BoltIcon,
  LightBulbIcon,
  PuzzlePieceIcon,
  SparklesIcon,
  ArrowRightIcon,
  MapPinIcon as SolidMapPinIcon,
  EnvelopeIcon as SolidEnvelopeIcon,
  PhoneIcon as SolidPhoneIcon,
  BuildingOfficeIcon,
  AcademicCapIcon,
  GlobeAmericasIcon,
  ArrowUpRightIcon
} from '@heroicons/react/24/outline';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

// Importing icons as inline SVG to avoid dependencies
const FaFacebook = ({ className }) => (
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" className={className}>
    <path d="M12 0c-6.627 0-12 5.373-12 12s5.373 12 12 12 12-5.373 12-12-5.373-12-12-12zm3 8h-1.6c-.656 0-.8.441-.8 1v1h2.4l-.2 2.6h-2.2v6.4h-3v-6.4h-2.2v-2.6h2.2v-1.6c0-1.288 1.403-2.4 3.018-2.4h1.782v2.4z"/>
  </svg>
);
const FaWeixin = ({ className }) => (
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" className={className}>
    <path d="M11.97 1.343c-6.103 0-11.05 4.673-11.05 10.435 0 2.222.846 4.316 2.361 6.007l-2.074 4.091 4.545-1.18c1.554.887 3.327 1.374 5.218 1.374 6.104 0 11.05-4.672 11.05-10.435s-4.946-10.435-11.05-10.435zM12 18.773c-1.637 0-3.178-.475-4.492-1.31l-3.238.841.87-1.717c-1.127-1.39-1.79-3.085-1.79-4.887 0-4.845 4.192-8.777 9.35-8.777s9.35 3.932 9.35 8.777-4.192 8.777-9.35 8.777zm3.17-5.127c-.015-.01-.03-.021-.044-.034l-1.92-1.92-1.897 1.897c-.201.201-.527.201-.728 0-.201-.2-.201-.528 0-.728l1.897-1.897-1.92-1.92c-.2-.2-.2-.527 0-.728.201-.2.528-.2.729 0l1.92 1.92 1.897-1.897c.2-.2.527-.2.728 0 .201.2.201.528 0 .728l-1.897 1.897 1.92 1.92c.2.2.2.527 0 .728-.201.201-.527.201-.728 0z"/>
  </svg>
);
const FaWhatsapp = ({ className }) => (
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" className={className}>
    <path d="M16.6 3.4A10.8 10.8 0 0012 2C6.5 2 2 6.5 2 12c0 2.2.7 4.3 2.1 6L2 22l4.2-1.1c1.6.9 3.4 1.4 5.2 1.4 5.5 0 10-4.5 10-10s-4.5-10-10-10zm4.5 10c-.1.3-.3.4-.6.5l-1.2.6c-.3.2-.5.1-.7-.1-.2-.2-.7-.8-1.4-1.6-.7-.8-1.4-1.5-1.9-1.5-.5 0-1.1.1-1.3.4-.2.2-.4.6-.5.9-.2.3-.3.7-.6.8-.3.2-.6.2-1.1.2-.5 0-1.3-.2-2.1-1-.8-.8-1.9-2.2-2-4-.1-1.4.9-2.1 1.2-2.3.2-.1.4-.2.6-.2.2-.1.5 0 .7.2s.3.4.5.8c.2.4.3.8.4 1s.2.5 0 .7-.4.5-.6.7-.3.3-.6.6-.4.5-.3 1 .1 1.2.5 1.5c.4.3.8.7 1.3 1.1s.9.7 1.3 1c.4.3.7.5 1.1.6.4.1.8.1 1.1-.1.3-.2.9-.6 1.4-.9s.9-.6 1.2-.4.7.1 1.2.5.8 1 1 1.5c.2.4.2.8.1 1.1-.1.3-.2.5-.4.7z"/>
  </svg>
);

// Two image URLs provided by the user for carousel switching
const image1Url = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ4RYCA9LOnQLn546B_um0JpLbtlPBixBAVpw&s";
const image2Url = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTjWAiOrvxnf8nRvD65lBGEz7ZkjvykfsM-PQ&s";

// Hero section image URL remains unique
const heroImageUrl = image1Url;

// Placeholder media for the "About Us" section, now using the unified URLs.
const aboutMedia = [
  image2Url,
  image1Url,
  image2Url,
  image1Url
];

const products = [
  {
    name: '液压标准砖',
    description: '采用高吨位液压成型，密度高、强度大，是承重结构和路面铺设的理想材料。',
    media: [
      image2Url,
      image1Url,
      image2Url
    ]
  },
  {
    name: '空心砖',
    description: '轻质、隔音、保温，有效降低建筑自重，加快施工进度，适用于非承重墙体。',
    media: [
      image1Url,
      image2Url,
      image1Url
    ]
  },
  {
    name: '透水砖',
    description: '高孔隙率设计，高效渗透雨水，缓解城市内涝，打造“海绵城市”生态路面。',
    media: [
      image2Url,
      image1Url,
      image2Url
    ]
  },
  {
    name: '植草砖',
    description: '独特网格结构，兼顾绿化与承重，广泛应用于停车场和消防通道，实现生态与功能的完美结合。',
    media: [
      image1Url,
      image2Url,
      image1Url
    ]
  },
];

const caseStudies = [
  {
    title: '城市道路改造',
    description: '为市区主要道路提供高强度透水砖，有效改善排水系统，提升城市面貌。',
    media: [
      image2Url,
      image1Url
    ]
  },
  {
    title: '大型商业中心',
    description: '供应空心砖和植草砖，在保证建筑质量的同时，兼顾了环保与绿化。',
    media: [
      image1Url,
      image2Url
    ]
  },
  {
    title: '生态工业园区',
    description: '铺设耐磨液压砖，为高负荷交通提供稳定基础，同时遵循可持续发展原则。',
    media: [
      image2Url,
      image1Url
    ]
  },
  {
    title: '私人别墅庭院',
    description: '定制化彩色砖，为客户打造独一无二的园林景观，彰显个性与品味。',
    media: [
      image1Url,
      image2Url
    ]
  }
];

const navLinks = [
  { name: '首页', href: '#hero' },
  { name: '关于我们', href: '#about' },
  { name: '产品中心', href: '#products' },
  { name: '成功案例', href: '#cases' },
  { name: '环保之选', href: '#sustainability' },
  { name: '联系我们', href: '#contact' },
];

// Animation variants for content fade-in
const contentVariants = {
  hidden: { opacity: 0, y: 50, filter: 'blur(10px)' },
  visible: { opacity: 1, y: 0, filter: 'blur(0px)', transition: { duration: 0.8, ease: "easeOut" } },
};

const staggerContainer = {
  visible: {
    transition: {
      staggerChildren: 0.1,
    },
  },
};

// Generic section component with improved immersive scroll effect and decorative lines
const ImmersiveSection = ({ id, title, children, className = '' }) => {
  const { ref, inView } = useInView({
    triggerOnce: false,
    threshold: 0.3,
  });

  return (
    <section id={id} className={`py-16 md:py-24 ${className} relative z-10`}>
      <motion.div
        className="container mx-auto px-4"
        ref={ref}
        initial="hidden"
        animate={inView ? 'visible' : 'hidden'}
        variants={contentVariants}
      >
        <motion.h2 variants={contentVariants} className="text-4xl md:text-5xl font-extrabold text-center mb-12 text-stone-800 relative">
          {/* Decorative glowing lines */}
          <div className="absolute left-0 top-1/2 -translate-y-1/2 w-full flex justify-center items-center">
            <span className="w-1/4 h-0.5 bg-gradient-to-r from-transparent to-amber-500/50 block rounded-full blur-sm"></span>
            <span className="mx-4 text-center">
                {title}
            </span>
            <span className="w-1/4 h-0.5 bg-gradient-to-l from-transparent to-amber-500/50 block rounded-full blur-sm"></span>
          </div>
          <span className="opacity-0">
            {/* The actual text is here for layout but hidden to allow the glowing line text to show */}
            {title}
          </span>
        </motion.h2>
        {children}
      </motion.div>
    </section>
  );
};

// Component for auto-switching images and videos with UNREGULAR TIMING
const MediaCarousel = ({ media, altText }) => {
  const [currentIndex, setCurrentIndex] = useState(0);
  const mediaRef = useRef(null);
  const isVideo = (url) => url && url.match(/\.(mp4|webm|ogg)$/i);
  const [intervalDuration, setIntervalDuration] = useState(5000); // 默认值

  // This useEffect will set a random interval for each instance
  useEffect(() => {
    // Only proceed if there is more than one media item to switch between
    if (media.length > 1) {
      // Generate a random duration between 4000ms and 7000ms
      const randomDuration = Math.floor(Math.random() * (7000 - 4000 + 1)) + 4000;
      setIntervalDuration(randomDuration);

      const timer = setInterval(() => {
        setCurrentIndex((prevIndex) => (prevIndex + 1) % media.length);
      }, randomDuration);

      return () => clearInterval(timer);
    }
  }, [media]);

  useEffect(() => {
    if (mediaRef.current && isVideo(media[currentIndex])) {
      mediaRef.current.play();
    }
  }, [currentIndex, media]);

  const currentMediaUrl = media[currentIndex];
  const isCurrentMediaVideo = isVideo(currentMediaUrl);

  return (
    <div className="relative w-full h-full">
      <AnimatePresence mode="wait">
        <motion.div
          key={currentIndex}
          initial={{ opacity: 0, scale: 1.05 }}
          animate={{ opacity: 1, scale: 1 }}
          exit={{ opacity: 0, scale: 0.95 }}
          transition={{ duration: 0.5 }}
          className="absolute inset-0 w-full h-full"
        >
          {isCurrentMediaVideo ? (
            <video
              ref={mediaRef}
              src={currentMediaUrl}
              alt={altText}
              className="w-full h-full object-cover rounded-3xl"
              autoPlay
              muted
              loop
              playsInline
            />
          ) : (
            <img
              src={currentMediaUrl}
              alt={altText}
              className="w-full h-full object-cover rounded-3xl"
            />
          )}
        </motion.div>
      </AnimatePresence>
    </div>
  );
};

// Hero section - height adjusted
const HeroSection = () => {
  const [typingText, setTypingText] = useState('');
  const fullText = '不仅仅生产砖，更是创造坚实未来。';
  const [ref, inView] = useInView({ triggerOnce: true });

  useEffect(() => {
    if (inView) {
      let i = 0;
      const typingInterval = setInterval(() => {
        if (i < fullText.length) {
          setTypingText((prev) => prev + fullText.charAt(i));
          i++;
        } else {
          clearInterval(typingInterval);
        }
      }, 100);
      return () => clearInterval(typingInterval);
    }
  }, [inView]);

  return (
    <div id="hero" className="relative isolate min-h-[70vh] bg-stone-900 text-white flex flex-col items-center justify-center pt-24 pb-12 overflow-hidden">
      <div className="absolute inset-0 z-0 opacity-30">
        <img src={heroImageUrl} alt="Hero Background" className="w-full h-full object-cover" />
      </div>
      <div className="absolute inset-0 bg-stone-900/60 z-10"></div>
      <div className="container mx-auto px-4 relative z-20 text-center py-16">
        <motion.div
          ref={ref}
          initial="hidden"
          animate={inView ? "visible" : "hidden"}
          variants={staggerContainer}
          className="max-w-4xl mx-auto"
        >
          <motion.h1
            variants={contentVariants}
            className="text-4xl md:text-7xl font-extrabold leading-tight mb-4 drop-shadow-lg"
          >
            鸿运砖业
          </motion.h1>
          <motion.p
            variants={contentVariants}
            className="text-xl md:text-3xl font-light mb-8 drop-shadow-md min-h-[3rem]"
          >
            {typingText}
          </motion.p>
          <motion.div variants={contentVariants} className="space-x-4">
            <a href="#contact" className="px-6 py-3 md:px-8 md:py-4 bg-amber-800 hover:bg-amber-700 text-white font-bold rounded-full transition-all duration-300 transform hover:scale-105 shadow-xl">
              获取报价
            </a>
            <a href="#products" className="px-6 py-3 md:px-8 md:py-4 border border-white text-white font-bold rounded-full transition-all duration-300 transform hover:bg-white hover:text-stone-900">
              探索产品
            </a>
          </motion.div>
        </motion.div>
      </div>
    </div>
  );
};

// About section with enhanced readability
const AboutSection = () => {
  const missionPoints = [
    { title: '卓越品质', icon: CheckBadgeIcon, description: '30年液压成型经验，确保每一块砖都坚固耐用，达到行业顶尖标准。' },
    { title: '环保先锋', icon: ShieldCheckIcon, description: '坚持免烧制生产，节约能源，减少碳排放，为可持续发展贡献力量。' },
    { title: '创新技术', icon: BoltIcon, description: '不断探索新材料与新工艺，提供更轻、更强、更环保的建筑解决方案。' },
  ];

  return (
    <ImmersiveSection id="about" title="关于我们">
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
        {/* Left side: Large media carousel with pre-reserved URL interface */}
        <motion.div variants={contentVariants} className="relative w-full h-[40rem] rounded-3xl overflow-hidden shadow-2xl">
          <MediaCarousel
            media={aboutMedia}
            altText="Our Core Values"
          />
        </motion.div>
        
        {/* Right side: Text with icons and enhanced readability */}
        <motion.div variants={staggerContainer} className="space-y-8">
          <motion.div variants={contentVariants}>
            <p className="text-lg md:text-xl font-medium text-stone-700 leading-relaxed flex items-start">
              <BuildingOfficeIcon className="h-8 w-8 text-amber-800 mr-4 flex-shrink-0" />
              <span>
                <span className="font-bold">鸿运砖业，</span>作为领先的专业砖材制造商，我们凭借对品质的执着追求和对创新的不断探索，已深耕行业三十载。我们不仅仅是砖材的生产者，更是建筑梦想的坚实基石。
              </span>
            </p>
          </motion.div>
          <motion.div variants={contentVariants}>
            <p className="text-lg md:text-xl font-semibold text-green-700 leading-relaxed flex items-start">
              <GlobeAmericasIcon className="h-8 w-8 text-green-700 mr-4 flex-shrink-0" />
              <span>
                我们的环保使命：<span className="font-bold">坚持绿色生产，构建可持续发展的未来。</span>
              </span>
            </p>
          </motion.div>
          <motion.div variants={contentVariants}>
            <p className="text-lg md:text-xl font-medium text-stone-700 leading-relaxed flex items-start">
              <AcademicCapIcon className="h-8 w-8 text-stone-800 mr-4 flex-shrink-0" />
              <span>
                我们专注于液压砖、空心砖和透水砖的研发与制造，为各类建筑项目提供高性能、高环保的解决方案。我们的产品被广泛应用于道路、住宅、商业和公共设施等领域，赢得了客户的广泛赞誉。
              </span>
            </p>
          </motion.div>
          
          <motion.div variants={staggerContainer} className="mt-8 grid grid-cols-1 md:grid-cols-3 gap-6">
            {missionPoints.map((feature, index) => (
              <motion.div variants={contentVariants} key={index} className="flex flex-col items-center text-center p-6 bg-stone-100 rounded-lg shadow-md hover:shadow-xl transition-shadow duration-300">
                <div className="mb-4 text-amber-800">
                  <feature.icon className="h-12 w-12" />
                </div>
                <h3 className="text-lg font-bold mb-2 text-stone-800">{feature.title}</h3>
                <p className="text-sm text-stone-500">{feature.description}</p>
              </motion.div>
            ))}
          </motion.div>
        </motion.div>
      </div>
    </ImmersiveSection>
  );
};

// Products section with a banner
const ProductsSection = () => {
  return (
    <ImmersiveSection id="products" title="产品中心">
      {/* Updated to a 2x2 grid on larger screens */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        <AnimatePresence>
          {products.map((product, index) => (
            <motion.div
              key={index}
              variants={contentVariants}
              className="bg-white rounded-xl shadow-lg overflow-hidden group hover:shadow-2xl transition-all duration-300 transform hover:scale-105"
            >
              <div className="relative w-full h-48">
                {/* 这里的图片轮播将使用不规则切换 */}
                <MediaCarousel media={product.media} altText={product.name} />
              </div>
              <div className="p-6">
                <h3 className="text-xl font-bold text-stone-800 mb-2">{product.name}</h3>
                <p className="text-stone-500 text-sm mb-4">{product.description}</p>
                <a href="#contact" className="inline-flex items-center text-amber-800 font-semibold hover:underline">
                  了解更多
                  <ArrowRightIcon className="w-4 h-4 ml-2" />
                </a>
              </div>
            </motion.div>
          ))}
        </AnimatePresence>
      </div>
    </ImmersiveSection>
  );
};

// Case studies section with professional-looking cards
const CaseStudiesSection = () => {
  return (
    <ImmersiveSection id="cases" title="成功案例">
      {/* Updated to a 2x2 grid on larger screens */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        {caseStudies.map((caseItem, index) => (
          <motion.div
            key={index}
            variants={contentVariants}
            className="bg-white rounded-xl shadow-lg overflow-hidden flex flex-col hover:shadow-2xl transition-shadow duration-300 transform hover:-translate-y-2"
          >
            {/* The image container is now a rounded square, not a circle */}
            <div className="relative w-full aspect-[4/3] overflow-hidden">
              {/* 这里的图片轮播也将使用不规则切换 */}
              <MediaCarousel media={caseItem.media} altText={caseItem.title} />
            </div>
            <div className="p-6 text-center flex-grow flex flex-col justify-center">
              <h3 className="text-xl font-bold text-stone-800 mb-2">{caseItem.title}</h3>
              <p className="text-stone-500 text-sm">{caseItem.description}</p>
            </div>
          </motion.div>
        ))}
      </div>
    </ImmersiveSection>
  );
};

// Sustainability section with chart
const SustainabilitySection = () => {
  const chartData = [
    { name: '2020', '增长率': 2.5 },
    { name: '2021', '增长率': 5.2 },
    { name: '2022', '增长率': 9.8 },
    { name: '2023', '增长率': 15.4 },
    { name: '2024', '增长率': 20.1 },
    { name: '2025', '增长率': 25.8 }, // 新增2025年数据
  ];

  return (
    <ImmersiveSection id="sustainability" title="我们的环保承诺" className="bg-stone-100">
      <div className="max-w-4xl mx-auto text-center mb-12">
        <p className="text-lg text-stone-600 mb-4">
          作为负责任的企业，我们将环境保护融入每一个生产环节。我们不仅提供高质量的砖材，更致力于为绿色建筑和可持续发展贡献力量。
        </p>
        <p className="text-lg text-stone-600 font-semibold">
          数据不会说谎：环保建材需求正快速增长。
        </p>
      </div>
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
        {/* Left side: Chart */}
        <motion.div variants={contentVariants} className="w-full h-80 lg:h-96 p-4 bg-white rounded-xl shadow-lg">
          <ResponsiveContainer width="100%" height="100%">
            <LineChart
              data={chartData}
              margin={{ top: 5, right: 30, left: 20, bottom: 5 }}
            >
              <CartesianGrid strokeDasharray="3 3" stroke="#e5e7eb" />
              <XAxis dataKey="name" stroke="#6b7280" />
              <YAxis unit="%" stroke="#6b7280" />
              <Tooltip />
              <Line type="monotone" dataKey="增长率" stroke="#A36A3C" strokeWidth={3} dot={{ fill: '#A36A3C', r: 5 }} activeDot={{ r: 8 }} />
            </LineChart>
          </ResponsiveContainer>
        </motion.div>

        {/* Right side: Sustainability content - NOW HORIZONTAL */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          <motion.div variants={contentVariants} className="flex flex-col items-center text-center p-8 bg-white rounded-lg shadow-md hover:shadow-xl transition-shadow duration-300">
            <div className="p-4 rounded-full bg-green-100 text-green-700 mb-4">
              <LightBulbIcon className="h-10 w-10" />
            </div>
            <h3 className="text-xl font-bold mb-2 text-stone-800">节能减排</h3>
            <p className="text-stone-500">免烧制生产工艺，大幅降低能源消耗，实现低碳生产。</p>
          </motion.div>
          <motion.div variants={contentVariants} className="flex flex-col items-center text-center p-8 bg-white rounded-lg shadow-md hover:shadow-xl transition-shadow duration-300">
            <div className="p-4 rounded-full bg-green-100 text-green-700 mb-4">
              <PuzzlePieceIcon className="h-10 w-10" />
            </div>
            <h3 className="text-xl font-bold mb-2 text-stone-800">循环利用</h3>
            <p className="text-stone-500">积极利用工业废渣，减少资源浪费，推动循环经济。</p>
          </motion.div>
          <motion.div variants={contentVariants} className="flex flex-col items-center text-center p-8 bg-white rounded-lg shadow-md hover:shadow-xl transition-shadow duration-300">
            <div className="p-4 rounded-full bg-green-100 text-green-700 mb-4">
              <SparklesIcon className="h-10 w-10" />
            </div>
            <h3 className="text-xl font-bold mb-2 text-stone-800">绿色生态</h3>
            <p className="text-stone-500">产品无污染、无辐射，为建筑和环境提供绿色、安全的保障。</p>
          </motion.div>
        </div>
      </div>
    </ImmersiveSection>
  );
};

// Services section
const ServicesSection = () => {
  const serviceItems = [
    { title: '专业咨询', icon: MegaphoneIcon, description: '提供全方位的技术支持和产品咨询，助您做出最佳选择。' },
    { title: '高效配送', icon: CircleStackIcon, description: '自有物流团队确保订单快速、准确地送达工地现场。' },
    { title: '定制服务', icon: TrophyIcon, description: '根据项目特殊需求，提供个性化的砖材颜色和尺寸定制服务。' },
  ];

  return (
    <ImmersiveSection id="services" title="我们的服务">
      {/* Updated to a 1x3 grid */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
        {serviceItems.map((service, index) => (
          <motion.div
            key={index}
            variants={contentVariants}
            className="flex flex-col items-center text-center p-8 bg-white rounded-lg shadow-lg hover:shadow-xl transition-all duration-300 transform hover:scale-105"
          >
            <div className="p-4 rounded-full bg-amber-100 text-amber-800 mb-4">
              <service.icon className="h-10 w-10" />
            </div>
            <h3 className="text-2xl font-bold text-stone-800 mb-2">{service.title}</h3>
            <p className="text-stone-500">{service.description}</p>
          </motion.div>
        ))}
      </div>
    </ImmersiveSection>
  );
};

// Professional Footer with a new, professional layout
const Footer = () => (
  <footer id="contact" className="bg-stone-950 text-white pt-16 pb-8">
    <div className="container mx-auto px-4">
      {/* Top section: Brand, Contact Info, and Nav */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-12 border-b border-stone-700 pb-12 mb-8">
        {/* Brand */}
        <div className="flex flex-col items-center md:items-start text-center md:text-left">
          <h3 className="text-3xl font-bold mb-2 text-amber-400">鸿运砖业</h3>
          <p className="text-stone-400 text-sm max-w-sm">三十年专注液压砖生产，为您打造坚固、环保的建筑基石。</p>
        </div>

        {/* Contact Info */}
        <div className="flex flex-col items-center md:items-start text-center md:text-left">
          <h4 className="text-xl font-semibold mb-4 text-stone-200">联系我们</h4>
          <ul className="space-y-3 text-stone-400 text-base">
            <li className="flex items-center space-x-3">
              <SolidPhoneIcon className="h-5 w-5 text-amber-400" />
              <span>+959250325400</span>
            </li>
            <li className="flex items-center space-x-3">
              <SolidEnvelopeIcon className="h-5 w-5 text-amber-400" />
              <span>hongyun@email.com</span>
            </li>
            <li className="flex items-center space-x-3">
              <SolidMapPinIcon className="h-5 w-5 text-amber-400" />
              <span>缅甸掸邦北部工业区</span>
            </li>
          </ul>
        </div>
        
        {/* Quick Links & Socials */}
        <div className="flex flex-col items-center md:items-start text-center md:text-left">
          <h4 className="text-xl font-semibold mb-4 text-stone-200">快捷导航</h4>
          <ul className="grid grid-cols-2 gap-x-8 gap-y-2 text-stone-400 text-sm">
            {navLinks.map((link) => (
              <li key={link.name}>
                <a href={link.href} className="hover:text-amber-400 transition-colors duration-200 flex items-center space-x-1">
                  <ArrowUpRightIcon className="w-4 h-4" />
                  <span>{link.name}</span>
                </a>
              </li>
            ))}
          </ul>
          <div className="flex space-x-4 mt-6">
            <a href="https://facebook.com" aria-label="Facebook" className="text-stone-400 hover:text-amber-500 transition-colors duration-200">
              <FaFacebook className="w-8 h-8" />
            </a>
            <a href="https://wa.me" aria-label="WhatsApp" className="text-stone-400 hover:text-green-500 transition-colors duration-200">
              <FaWhatsapp className="w-8 h-8" />
            </a>
            <a href="https://wechat.com" aria-label="WeChat" className="text-stone-400 hover:text-green-500 transition-colors duration-200">
              <FaWeixin className="w-8 h-8" />
            </a>
          </div>
        </div>
      </div>
      
      {/* Bottom copyright section */}
      <div className="flex flex-col items-center text-sm text-stone-500 space-y-2">
        <p>版权所有 &copy; 2024 鸿运砖业. 保留所有权利。</p>
        <p>由 鸿运砖业 技术团队设计与开发</p>
      </div>
    </div>
  </footer>
);

const App = () => {
  const [isNavVisible, setIsNavVisible] = useState(true);
  const lastScrollY = useRef(0);

  // Add meta tags programmatically for SEO
  useEffect(() => {
    // Check if meta tags already exist to avoid duplication
    if (document.head.querySelector('[name="description"]')) return;

    const createMetaTag = (name, content) => {
      const meta = document.createElement('meta');
      meta.name = name;
      meta.content = content;
      return meta;
    };

    const descriptionContent = "腊戌鸿运砖业，缅甸掸邦北部的专业液压砖生产商。我们提供高品质的免烧液压砖、空心砖、透水砖、植草砖等环保建材，服务腊戌市区、贵概镇、南渡镇、芒友镇等周边区域。拥有30年行业经验，是值得信赖的建筑材料供应商和建材配送商。";
    const keywordsContent = "腊戌砖厂,腊戌市砖厂,液压砖,腊戌建材,腊戌市建材,缅甸砖厂,缅甸建材,贵概镇砖厂,芒友镇砖厂,南渡镇砖厂,腊戌镇砖厂,掸邦砖厂,腊戌液压砖,腊戌免烧砖,环保砖,建筑砖材,腊戌建材供应商,砖块批发,工程砖材,液压成型砖,水泥砖,空心砖,透水砖,植草砖,路面砖,彩色砖,腊戌砖块供应,砖材批发,建材配送,腊戌市建材,掸邦建材,腊戌砖业,砖厂设备,建材机械,腊戌工业,腊戌制造业,腊戌市区建材";

    // Create and append the meta tags
    document.head.appendChild(createMetaTag('description', descriptionContent));
    document.head.appendChild(createMetaTag('keywords', keywordsContent));

    // Also set the title dynamically
    document.title = "腊戌鸿运砖业 - 缅甸腊戌市专业液压砖、空心砖、透水砖制造商 | 服务周边地区";
  }, []);

  useEffect(() => {
    const handleScroll = () => {
      // Show nav at the very top of the page
      if (window.scrollY <= 0) {
        setIsNavVisible(true);
      } else if (window.scrollY < lastScrollY.current) {
        // Scrolling up
        setIsNavVisible(true);
      } else {
        // Scrolling down
        setIsNavVisible(false);
      }
      lastScrollY.current = window.scrollY;
    };
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  return (
    <div className="min-h-screen bg-stone-100 font-sans text-stone-900 overflow-x-hidden">
      <header className={`fixed top-0 left-0 w-full z-50 transition-transform duration-300 ${isNavVisible ? 'translate-y-0' : '-translate-y-full'} shadow-lg`}>
        <nav className="container mx-auto px-4 py-4 flex justify-between items-center bg-white rounded-b-xl">
          <a href="#hero" className="text-2xl font-bold text-amber-700">
            鸿运砖业
          </a>
          <div className="hidden md:flex space-x-6">
            {navLinks.map((link) => (
              <a
                key={link.name}
                href={link.href}
                className="text-stone-600 hover:text-amber-700 font-medium transition-colors duration-200"
              >
                {link.name}
              </a>
            ))}
          </div>
        </nav>
      </header>
      
      <main>
        <HeroSection />
        <AboutSection />
        <ProductsSection />
        <CaseStudiesSection />
        <SustainabilitySection />
        <ServicesSection />
      </main>

      <Footer />
    </div>
  );
};

export default App;
